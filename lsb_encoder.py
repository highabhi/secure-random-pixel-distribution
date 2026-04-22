from srpd_core import SteganographyError
def encode_message(message):
    """
    Prepare message for encoding with length prefix
    """
    message_bytes = message.encode('utf-8')
    # Encode message length (16 bits allows up to 65535 bytes)
    length_bits = [int(b) for b in f"{len(message_bytes):016b}"]

    message_bits = [int(b) for b in ''.join(f'{byte:08b}' for byte in message_bytes)]
    return length_bits + message_bits
def lsb_embed(image_data, message_bits):
    """
    Embed message bits using LSB steganography
    """
    if len(message_bits) > len(image_data):
        raise SteganographyError("Message too large for image capacity")
    image_bytes = bytearray(image_data)
    for i, bit in enumerate(message_bits):
        image_bytes[i] = (image_bytes[i] & 0b11111110) | bit
    return bytes(image_bytes)
def lsb_embed_with_srpd(image_data, width, height, mode, pixel_locations, message_bits):
    """
    LSB embedding using SRPD pixel locations (non-sequential)
    """
    mode_channels = {'RGB': 3, 'RGBA': 4, 'L': 1}
    channels = mode_channels.get(mode, 3)
    total_capacity = len(pixel_locations) * channels
    if len(message_bits) > total_capacity:
        raise SteganographyError(f"Message too large: {len(message_bits)} bits > {total_capacity} capacity")
    image_bytes = bytearray(image_data)
    for bit_index, bit in enumerate(message_bits):
        pixel_index = bit_index // channels
        channel_offset = bit_index % channels
        if pixel_index >= len(pixel_locations):
            break
        x, y = pixel_locations[pixel_index]
        byte_index = (y * width + x) * channels + channel_offset
        if byte_index < len(image_bytes):
            image_bytes[byte_index] = (image_bytes[byte_index] & 0b11111110) | bit
    return bytes(image_bytes)
