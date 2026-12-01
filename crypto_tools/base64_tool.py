# base64_tool.py
# Base64 is NOT encryption - it's an ENCODING. There is no key at all;
# anyone can reverse it instantly. It's included here because attackers
# genuinely do use base64 to disguise malicious commands/data so they
# don't look suspicious at a glance - a security analyst needs to
# recognize base64 text and be able to decode it on sight.

import base64


def encode(text):
    return base64.b64encode(text.encode()).decode()


def decode(encoded_text):
    return base64.b64decode(encoded_text.encode()).decode()
