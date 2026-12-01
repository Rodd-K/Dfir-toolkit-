# log_parser.py
# Reads a simple login-log file and turns each line into structured data
# other modules can work with, instead of raw text.
#
# Expected log line format:
# 2026-10-13 08:15:32 SUCCESS login for user admin from 192.168.1.10
# 2026-10-13 08:15:40 FAILED login for user admin from 192.168.1.50

import re

LOG_PATTERN = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"(?P<status>SUCCESS|FAILED) login for user (?P<user>\S+) from (?P<ip>\S+)"
)


def parse_line(line):
    """Turns one log line into a dictionary, or None if it doesn't match."""
    match = LOG_PATTERN.match(line.strip())
    if not match:
        return None
    return match.groupdict()


def parse_log_file(filepath):
    """Reads a whole log file and returns a list of parsed entry dictionaries.
    Lines that don't match the expected format are skipped."""
    entries = []
    with open(filepath, "r") as f:
        for line in f:
            entry = parse_line(line)
            if entry:
                entries.append(entry)
    return entries
