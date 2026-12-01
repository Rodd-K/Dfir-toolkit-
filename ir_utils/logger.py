# logger.py
# Timestamped incident logging, shared by every package in the project.

from datetime import datetime

LOG_FILE = "incident_log.txt"


def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}"
    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")
    return line
