# failed_login_detector.py
# Pulls out just the failed login attempts from a parsed log, using
# log_parser.py from the SAME package to do the actual parsing.

from log_analysis.log_parser import parse_log_file


def find_failed_logins(filepath):
    """Returns a list of entries where status is FAILED."""
    entries = parse_log_file(filepath)
    return [e for e in entries if e["status"] == "FAILED"]


def print_failed_logins(filepath):
    failed = find_failed_logins(filepath)
    print(f"\nFailed login attempts found: {len(failed)}")
    print("-" * 40)
    for entry in failed:
        print(f"{entry['timestamp']}  user={entry['user']:<10} from {entry['ip']}")
    print("-" * 40)
    return failed
