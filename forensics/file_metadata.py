# file_metadata.py
# Pulls basic forensic metadata out of a file - size and timestamps.
# This is often the FIRST thing an investigator checks about a file:
# when was it created, when was it last changed, how big is it.

import os
from datetime import datetime


def get_metadata(filepath):
    stats = os.stat(filepath)
    return {
        "path": filepath,
        "size_bytes": stats.st_size,
        "created": datetime.fromtimestamp(stats.st_ctime).strftime("%Y-%m-%d %H:%M:%S"),
        "modified": datetime.fromtimestamp(stats.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
        "accessed": datetime.fromtimestamp(stats.st_atime).strftime("%Y-%m-%d %H:%M:%S"),
    }


def print_metadata(filepath):
    meta = get_metadata(filepath)
    print(f"\n--- Metadata: {filepath} ---")
    for key, value in meta.items():
        if key == "path":
            continue
        print(f"{key}: {value}")
    print("-" * 30)
    return meta
