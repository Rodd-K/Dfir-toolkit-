# ioc_matcher.py
# IOC = "Indicator of Compromise" - a known-bad domain, IP, or file hash
# that security teams share with each other. This module checks values
# against a small SAMPLE list (all fictional/placeholder entries - a
# real tool would load this from a live threat-intelligence feed).

KNOWN_BAD_DOMAINS = {
    "malicious-test.example",
    "phishy-login.example",
    "totally-not-malware.example",
}

KNOWN_BAD_IPS = {
    "203.0.113.66",
    "198.51.100.23",
}

KNOWN_BAD_HASHES = {
    "e99a18c428cb38d5f260853678922e03",  # sample/fictional MD5
}


def check_domain(domain):
    return domain.lower() in KNOWN_BAD_DOMAINS


def check_ip(ip):
    return ip in KNOWN_BAD_IPS


def check_hash(file_hash):
    return file_hash.lower() in KNOWN_BAD_HASHES


def scan_text_for_iocs(text):
    """Scans a block of text (e.g. a log entry or email) for any known IOC."""
    matches = []
    for domain in KNOWN_BAD_DOMAINS:
        if domain in text:
            matches.append(("domain", domain))
    for ip in KNOWN_BAD_IPS:
        if ip in text:
            matches.append(("ip", ip))
    for file_hash in KNOWN_BAD_HASHES:
        if file_hash in text:
            matches.append(("hash", file_hash))
    return matches


def print_ioc_scan(text):
    matches = scan_text_for_iocs(text)
    print("\nScanning text for known indicators of compromise...")
    print("-" * 40)
    if matches:
        for kind, value in matches:
            print(f"⚠ Matched {kind}: {value}")
    else:
        print("No known IOCs found in this text.")
    print("-" * 40)
    return matches
