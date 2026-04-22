def lsb_extract(image_data, max_length=None):
    """
    Extract LSBs from image data
    """
    message_bits = [b & 1 for b in image_data]
    if max_length:
        message_bits = message_bits[:max_length]
    return message_bits
def lsb_extract_with_srpd(image_data, width, height, mode, pixel_locations, num_bits):
    """
    LSB extraction using SRPD pixel locations
    """
    mode_channels = {'RGB': 3, 'RGBA': 4, 'L': 1}
    channels = mode_channels.get(mode, 3)
    message_bits = []
    for bit_index in range(num_bits):
        pixel_index = bit_index // channels
        channel_offset = bit_index % channels
        if pixel_index >= len(pixel_locations):
            break
        x, y = pixel_locations[pixel_index]
        byte_index = (y * width + x) * channels + channel_offset
        if byte_index < len(image_data):
            message_bits.append(image_data[byte_index] & 1)
        else:
            break
    return message_bits
def decode_message(message_bits):
    """
    Convert message bits to original message string
    """
    # Extract message length (first 16 bits)
    length_bits = message_bits[:16]
    message_length = int(''.join(map(str, length_bits)), 2)
    # Extract message bits
    message_bit_stream = message_bits[16:16 + message_length * 8]

    decoded_bytes = bytearray()
    for i in range(0, len(message_bit_stream), 8):
        byte_bits = message_bit_stream[i:i+8]
        if len(byte_bits) == 8:
            decoded_bytes.append(int(''.join(map(str, byte_bits)), 2))
    return decoded_bytes.decode('utf-8')
