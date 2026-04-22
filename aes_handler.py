from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes
from srpd_core import SteganographyError, serialize_coordinates, deserialize_coordinates
def derive_key(passphrase, salt, key_length=16):
    """
    Derive encryption key from passphrase using PBKDF2
    """
    return PBKDF2(passphrase.encode(), salt, dkLen=key_length)
def encrypt_coordinates(pixel_locations, key):
    """
    Encrypt pixel coordinates using AES-GCM with authentication
    """
    plaintext = serialize_coordinates(pixel_locations)
    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext)
    return cipher.nonce + tag + ciphertext
def decrypt_coordinates(encrypted_data, key):
    """
    Decrypt and verify pixel coordinates
    """
    nonce = encrypted_data[:16]
    tag = encrypted_data[16:32]
    ciphertext = encrypted_data[32:]
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    try:
        plaintext = cipher.decrypt_and_verify(ciphertext, tag)
    except ValueError as e:
        raise SteganographyError(f"Coordinate decryption failed - authentication error: {e}")
    return deserialize_coordinates(plaintext)
