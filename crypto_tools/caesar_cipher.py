# caesar_cipher.py
# The oldest cipher in the book (literally - Julius Caesar used it).
# Shifts every letter forward by a fixed number of places in the alphabet.
# NOT secure for real use - it's here to teach the core idea of encryption:
# turning readable text into unreadable text using a repeatable rule (and
# a "key", here the shift amount) that can also reverse the process.

import string


def _shift_text(text, shift):
    result = []
    for char in text:
        if char in string.ascii_uppercase:
            index = (ord(char) - ord("A") + shift) % 26
            result.append(chr(index + ord("A")))
        elif char in string.ascii_lowercase:
            index = (ord(char) - ord("a") + shift) % 26
            result.append(chr(index + ord("a")))
        else:
            result.append(char)  # leave spaces, numbers, punctuation untouched
    return "".join(result)


def encrypt(text, shift):
    return _shift_text(text, shift)


def decrypt(text, shift):
    return _shift_text(text, -shift)
