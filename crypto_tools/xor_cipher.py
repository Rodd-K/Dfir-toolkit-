# xor_cipher.py
# XOR ("exclusive or") encryption: combines each byte of the text with a
# byte from a repeating key. XOR is special because applying the SAME
# key a second time perfectly undoes it - which is why encrypt() and
# decrypt() below are actually the same operation.
#
# We store the result as a hex string (not raw bytes) so it's safe to
# print and copy around, since XOR output often isn't valid text.

def _xor_bytes(data, key):
    key_bytes = key.encode()
    return bytes(b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(data))


def encrypt(text, key):
    """Encrypts text with a repeating-key XOR, returns a hex string."""
    data = text.encode()
    encrypted = _xor_bytes(data, key)
    return encrypted.hex()


def decrypt(hex_string, key):
    """Reverses encrypt(): takes the hex string back to the original text."""
    data = bytes.fromhex(hex_string)
    decrypted = _xor_bytes(data, key)
    return decrypted.decode()
