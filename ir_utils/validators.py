# validators.py
# Small reusable "is this input valid?" checks, shared across packages.

import ipaddress
import os


def is_valid_ip(value):
    try:
        ipaddress.ip_address(value)
        return True
    except ValueError:
        return False


def is_valid_filepath(value):
    return os.path.isfile(value)
