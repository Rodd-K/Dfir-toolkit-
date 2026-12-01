# timeline_builder.py
# Builds a simple timeline of every file in a folder, sorted by when it
# was last modified. Investigators use timelines like this to see what
# happened, and in what order, during an incident.

import os
from datetime import datetime


def build_timeline(folder_path):
    """Returns a list of (modified_time, filename) tuples, oldest first."""
    entries = []
    for filename in os.listdir(folder_path):
        full_path = os.path.join(folder_path, filename)
        if os.path.isfile(full_path):
            mtime = os.path.getmtime(full_path)
            entries.append((mtime, filename))
    entries.sort(key=lambda item: item[0])
    return entries


def print_timeline(folder_path):
    entries = build_timeline(folder_path)
    print(f"\n--- File Timeline: {folder_path} ---")
    for mtime, filename in entries:
        readable_time = datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M:%S")
        print(f"{readable_time}   {filename}")
    print("-" * 30)
    return entries
