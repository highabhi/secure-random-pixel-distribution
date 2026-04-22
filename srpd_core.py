import secrets
import random
import struct
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes
class SteganographyError(Exception):
    """Custom exception for steganography-related errors"""
    pass
def generate_srpd_pixel_locations(image_width, image_height, num_pixels, seed=None):
    """
    Generate secure random pixel locations using SRPD algorithm
    """
    if num_pixels > image_width * image_height:
        raise SteganographyError("Number of pixels exceeds total image pixels")
    selected_pixels = set()
    if seed is not None:
        # Deterministic mode for reproducibility
        rng = random.Random(seed)
        while len(selected_pixels) < num_pixels:
            x = rng.randrange(image_width)
            y = rng.randrange(image_height)
            selected_pixels.add((x, y))
    else:
        # Cryptographically secure mode using CSPRNG
        while len(selected_pixels) < num_pixels:
            x = secrets.randbelow(image_width)
            y = secrets.randbelow(image_height)
            selected_pixels.add((x, y))
    return list(selected_pixels)
def serialize_coordinates(pixel_locations):
    """
    Serialize pixel coordinates to binary format
    """
    return b''.join(
        struct.pack(">II", x, y)
        for x, y in pixel_locations
    )
def deserialize_coordinates(data):
    """
    Deserialize binary data to pixel coordinates
    """
    pixel_locations = []
    for i in range(0, len(data), 8):
        if i + 8 <= len(data):
            x, y = struct.unpack(">II", data[i:i+8])
            pixel_locations.append((x, y))
    return pixel_locations
