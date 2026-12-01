# file_type_detector.py
# Looks at a file's actual CONTENT (its first few bytes, called "magic
# bytes") to identify its real type, rather than trusting the file
# extension - which is easy to fake. A detector like this is defensive:
# it helps an investigator notice when a file's name is lying about
# what it actually is.

MAGIC_BYTES = {
    b"\x89PNG\r\n\x1a\n": "PNG image",
    b"\xff\xd8\xff": "JPEG image",
    b"%PDF-": "PDF document",
    b"PK\x03\x04": "ZIP archive (or .docx/.xlsx/.pptx)",
    b"MZ": "Windows executable (.exe/.dll)",
    b"\x7fELF": "Linux executable (ELF)",
}


def detect_file_type(filepath):
    """Reads the first few bytes of a file and matches them against
    known file signatures. Returns the detected type, or 'Unknown'."""
    with open(filepath, "rb") as f:
        header = f.read(16)

    for signature, filetype in MAGIC_BYTES.items():
        if header.startswith(signature):
            return filetype
    return "Unknown (no matching signature)"


def print_type_report(filepath):
    detected = detect_file_type(filepath)
    extension = filepath.split(".")[-1].lower() if "." in filepath else "(none)"
    print(f"\nFile: {filepath}")
    print(f"Extension says:   .{extension}")
    print(f"Content says:     {detected}")
    print("-" * 30)
    return detected
