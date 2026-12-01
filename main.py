# main.py
# DIGITAL FORENSICS & INCIDENT RESPONSE (DFIR) TOOLKIT
#
# Same idea as the Cyber Security Audit Toolkit - four feature packages
# plus one shared library, coordinated from a single main.py - but
# built around a different set of real security tasks: log analysis,
# cryptography basics, threat intelligence, and file forensics.
#
# Project layout:
#
#   dfir_toolkit/
#   |-- main.py
#   |-- sample_auth.log          (practice data for the log analysis menu)
#   |-- log_analysis/     (package)
#   |   |-- __init__.py
#   |   |-- log_parser.py
#   |   |-- failed_login_detector.py
#   |   `-- brute_force_detector.py
#   |-- crypto_tools/     (package)
#   |   |-- __init__.py
#   |   |-- caesar_cipher.py
#   |   |-- xor_cipher.py
#   |   `-- base64_tool.py
#   |-- threat_intel/     (package)
#   |   |-- __init__.py
#   |   |-- url_analyzer.py
#   |   |-- domain_checker.py
#   |   `-- ioc_matcher.py
#   |-- forensics/        (package)
#   |   |-- __init__.py
#   |   |-- file_metadata.py
#   |   |-- file_type_detector.py
#   |   `-- timeline_builder.py
#   `-- ir_utils/         (our own shared library)
#       |-- __init__.py
#       |-- logger.py
#       |-- validators.py
#       `-- reports.py

from log_analysis.brute_force_detector import print_brute_force_report
from log_analysis.failed_login_detector import print_failed_logins

from crypto_tools import caesar_cipher, xor_cipher, base64_tool

from threat_intel.url_analyzer import print_url_report
from threat_intel.domain_checker import print_domain_report
from threat_intel.ioc_matcher import print_ioc_scan

from forensics.file_metadata import print_metadata
from forensics.file_type_detector import print_type_report
from forensics.timeline_builder import print_timeline

from ir_utils.logger import log
from ir_utils.reports import print_header

case_notes = {}


def menu():
    print_header("DFIR TOOLKIT")
    print("1. Log Analysis")
    print("2. Cryptography Tools")
    print("3. Threat Intelligence")
    print("4. Digital Forensics")
    print("5. Generate Incident Report")
    print("6. Exit")


def log_analysis_menu():
    print_header("LOG ANALYSIS")
    path = input("Log file path (press Enter for sample_auth.log): ").strip() or "sample_auth.log"
    print_failed_logins(path)
    suspects = print_brute_force_report(path, threshold=3)
    log(f"Log analysis run on {path}")
    case_notes["Log Analysis"] = len(suspects) == 0


def crypto_menu():
    print_header("CRYPTOGRAPHY TOOLS")
    print("1. Caesar cipher")
    print("2. XOR cipher")
    print("3. Base64 encode/decode")
    choice = input("Choose (1-3): ").strip()

    if choice == "1":
        text = input("Text: ")
        shift = int(input("Shift amount (e.g. 3): "))
        encrypted = caesar_cipher.encrypt(text, shift)
        print("Encrypted:", encrypted)
        print("Decrypted back:", caesar_cipher.decrypt(encrypted, shift))
    elif choice == "2":
        text = input("Text: ")
        key = input("Key: ")
        encrypted = xor_cipher.encrypt(text, key)
        print("Encrypted (hex):", encrypted)
        print("Decrypted back:", xor_cipher.decrypt(encrypted, key))
    elif choice == "3":
        text = input("Text to encode: ")
        encoded = base64_tool.encode(text)
        print("Encoded:", encoded)
        print("Decoded back:", base64_tool.decode(encoded))
    else:
        print("Invalid option.")
        return

    log("Cryptography tool used")
    case_notes["Cryptography"] = True


def threat_intel_menu():
    print_header("THREAT INTELLIGENCE")
    print("1. Analyze a URL")
    print("2. Check a domain")
    print("3. Scan text for known indicators (IOCs)")
    choice = input("Choose (1-3): ").strip()

    if choice == "1":
        url = input("URL: ").strip()
        findings = print_url_report(url)
        case_notes["Threat Intelligence"] = not any(findings.values())
    elif choice == "2":
        domain = input("Domain: ").strip()
        findings = print_domain_report(domain)
        case_notes["Threat Intelligence"] = not findings["on_known_bad_list"]
    elif choice == "3":
        text = input("Text to scan: ")
        matches = print_ioc_scan(text)
        case_notes["Threat Intelligence"] = len(matches) == 0
    else:
        print("Invalid option.")
        return

    log("Threat intelligence check run")


def forensics_menu():
    print_header("DIGITAL FORENSICS")
    print("1. File metadata")
    print("2. File type check (extension vs real content)")
    print("3. Build a folder timeline")
    choice = input("Choose (1-3): ").strip()

    if choice == "1":
        path = input("File path: ").strip()
        print_metadata(path)
        case_notes["Forensics"] = True
    elif choice == "2":
        path = input("File path: ").strip()
        print_type_report(path)
        case_notes["Forensics"] = True
    elif choice == "3":
        folder = input("Folder path: ").strip()
        print_timeline(folder)
        case_notes["Forensics"] = True
    else:
        print("Invalid option.")
        return

    log("Forensics check run")


def generate_incident_report():
    if not case_notes:
        print("\nRun at least one check first (options 1-4), then come back here.\n")
        return
    print_header("INCIDENT REPORT SUMMARY")
    for section, ok in case_notes.items():
        mark = "✓ clean" if ok else "⚠ needs review"
        print(f"{section:<20} {mark}")
    log(f"Incident report generated: {case_notes}")
    print()


def main():
    while True:
        menu()
        choice = input("\nSelect option: ").strip()

        if choice == "1":
            log_analysis_menu()
        elif choice == "2":
            crypto_menu()
        elif choice == "3":
            threat_intel_menu()
        elif choice == "4":
            forensics_menu()
        elif choice == "5":
            generate_incident_report()
        elif choice == "6":
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid option, try again.\n")


if __name__ == "__main__":
    main()
