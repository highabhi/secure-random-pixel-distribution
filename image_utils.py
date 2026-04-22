import os
import math
from PIL import Image


def calculate_image_capacity(image_path):
    """
    Calculate the embedding capacity of an image
    """
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image file not found: {image_path}")

    with Image.open(image_path) as img:
        width, height = img.size
        mode = img.mode

        mode_channels = {
            'RGB': 3,
            'RGBA': 4,
            'L': 1
        }

        channels = mode_channels.get(mode, 3)

        # Calculate capacity (1 bit per channel)
        capacity_bits = width * height * channels
        capacity_bytes = capacity_bits // 8

        return {
            'image_details': {
                'path': image_path,
                'format': img.format,
                'mode': mode,
                'size': f"{width}x{height}",
                'width': width,
                'height': height,
                'channels': channels
            },
            'capacity': {
                'capacity_bits': capacity_bits,
                'capacity_bytes': capacity_bytes,
                'text_chars_estimate': math.floor(capacity_bytes / 2)
            }
        }


def display_capacity_report(image_path):
    """
    Display detailed capacity report for an image

    """
    try:
        info = calculate_image_capacity(image_path)

        print("\n" + "="*60)
        print("Image Capacity Report")
        print("="*60)
        print(f"\nImage: {info['image_details']['path']}")
        print(f"Dimensions: {info['image_details']['size']}")
        print(f"Color Mode: {info['image_details']['mode']}")
        print(f"Channels: {info['image_details']['channels']}")
        print(f"\nEmbedding Capacity:")
        print(f"  Total Bits: {info['capacity']['capacity_bits']:,}")
        print(f"  Total Bytes: {info['capacity']['capacity_bytes']:,}")
        print(f"  Estimated Text: ~{info['capacity']['text_chars_estimate']:,} characters")
        print("="*60 + "\n")

    except Exception as e:
        print(f"Error generating capacity report: {e}")


def validate_image(image_path):
    """
    Validate if image can be used for steganography

    """
    try:
        with Image.open(image_path) as img:
            if img.mode not in ['RGB', 'RGBA', 'L']:
                return False
            return True
    except Exception:
        return False

