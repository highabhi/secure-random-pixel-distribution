import base64
from getpass import getpass
from PIL import Image, PngImagePlugin
from Crypto.Random import get_random_bytes
from srpd_core import generate_srpd_pixel_locations, SteganographyError
from aes_handler import derive_key, encrypt_coordinates, decrypt_coordinates
from lsb_encoder import encode_message, lsb_embed
from lsb_decoder import lsb_extract, decode_message
def embed_message_metadata(image_path, message, output_path, passphrase=None, seed=None):
    """
    Embed message in image with coordinates stored in PNG metadata
    """
    with Image.open(image_path) as img:
        if img.mode != 'RGB':
            img = img.convert('RGB')
        image_width, image_height = img.size
        image_data = img.tobytes()
    message_bits = encode_message(message)
    if len(message_bits) > len(image_data):
        raise SteganographyError("Message too large for image capacity")
    num_pixels = len(message_bits)
    pixel_locations = generate_srpd_pixel_locations(
        image_width, image_height, num_pixels, seed
    )
    modified_image_data = lsb_embed(image_data, message_bits)
    if not passphrase:
        passphrase = getpass("Enter passphrase to protect coordinates: ")
    salt = get_random_bytes(16)
    key = derive_key(passphrase, salt)
    encrypted_coordinates = encrypt_coordinates(pixel_locations, key)
    # Save with metadata
    with Image.frombytes('RGB', (image_width, image_height), modified_image_data) as stego_img:
        metadata = PngImagePlugin.PngInfo()
        metadata.add_text("SRPD_COORDINATES", base64.b64encode(encrypted_coordinates).decode('utf-8'))
        metadata.add_text("SALT", base64.b64encode(salt).decode('utf-8'))
        stego_img.save(output_path, "PNG", pnginfo=metadata)
    return {
        'output_path': output_path,
        'salt': salt.hex(),
        'message_size': len(message),
        'bits_embedded': len(message_bits)
    }
def extract_message_metadata(stego_image_path, passphrase=None):
    """
    Extract message from image with metadata-stored coordinates
    """
    with Image.open(stego_image_path) as img:
        metadata = img.text
        if 'SRPD_COORDINATES' not in metadata or 'SALT' not in metadata:
            raise SteganographyError("No steganographic metadata found in image")
        encrypted_coordinates = base64.b64decode(metadata['SRPD_COORDINATES'])
        salt = base64.b64decode(metadata['SALT'])
        image_data = img.tobytes()
    if not passphrase:
        passphrase = getpass("Enter passphrase to decrypt coordinates: ")
    key = derive_key(passphrase, salt)
    pixel_locations = decrypt_coordinates(encrypted_coordinates, key)
    message_bits = lsb_extract(image_data)
    extracted_message = decode_message(message_bits)
    return extracted_message
