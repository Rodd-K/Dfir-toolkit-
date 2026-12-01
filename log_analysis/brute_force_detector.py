# brute_force_detector.py
# Looks for a classic brute-force pattern: the SAME ip address racking up
# several failed logins. Reuses failed_login_detector.py from this
# same package instead of re-parsing the log itself.

from collections import Counter
from log_analysis.failed_login_detector import find_failed_logins


def detect_brute_force(filepath, threshold=3):
    """
    Returns a dictionary of {ip: failed_count} for every IP that failed
    to log in at least `threshold` times.
    """
    failed = find_failed_logins(filepath)
    ip_counts = Counter(entry["ip"] for entry in failed)
    return {ip: count for ip, count in ip_counts.items() if count >= threshold}


def print_brute_force_report(filepath, threshold=3):
    suspects = detect_brute_force(filepath, threshold)
    print(f"\nBrute-force check (threshold: {threshold}+ failed attempts)")
    print("-" * 40)
    if suspects:
        for ip, count in suspects.items():
            print(f"⚠ {ip:<16} {count} failed attempts")
    else:
        print("No IP crossed the threshold.")
    print("-" * 40)
    return suspects
