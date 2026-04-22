"""
SRPD Steganography Tool - Command Line Interface
Enhanced Image Steganography Using Secure Random Pixel Distribution
"""

import os
import sys
from getpass import getpass

from metadata_handler import embed_message_metadata, extract_message_metadata
from file_handler import embed_message_file, extract_message_file
from srpd_core import SteganographyError


def print_banner():
    """Display application banner"""
    print("\n" + "="*60)
    print("SRPD: Secure Random Pixel Distribution Steganography")
    print("Enhanced Image Steganography Tool")
    print("="*60 + "\n")


def embed_menu():
    """Menu for embedding messages"""
    print("\n--- Embed Secret Message ---")
    print("1. Metadata Method (Recommended)")
    print("2. File-Based Method")
    print("3. Back to Main Menu")

    choice = input("\nSelect embedding method (1-3): ").strip()

    if choice == '1':
        embed_with_metadata()
    elif choice == '2':
        embed_with_file()
    elif choice == '3':
        return
    else:
        print("Invalid choice")


def embed_with_metadata():
    """Embed using metadata method"""
    try:
        image_path = input("Enter input image path: ").strip()
        if not os.path.exists(image_path):
            print(f"Error: Image file '{image_path}' not found")
            return

        message = input("Enter secret message: ").strip()
        if not message:
            print("Error: Message cannot be empty")
            return

        output_path = input("Enter output image path (default: stego_output.png): ").strip()
        if not output_path:
            output_path = "stego_output.png"

        print("\nEmbedding message...")
        result = embed_message_metadata(image_path, message, output_path)

        print("\n✓ Embedding Complete!")
        print(f"  Stego image saved: {result['output_path']}")
        print(f"  Message size: {result['message_size']} characters")
        print(f"  Bits embedded: {result['bits_embedded']}")
        print(f"  Salt (save this): {result['salt']}")
        print("\n  Note: Passphrase and salt are required for extraction")

    except SteganographyError as e:
        print(f"\nEmbedding Error: {e}")
    except Exception as e:
        print(f"\nUnexpected Error: {e}")


def embed_with_file():
    """Embed using file-based method"""
    try:
        image_path = input("Enter input image path: ").strip()
        if not os.path.exists(image_path):
            print(f"Error: Image file '{image_path}' not found")
            return

        message = input("Enter secret message: ").strip()
        if not message:
            print("Error: Message cannot be empty")
            return

        output_image = input("Enter output image path (default: stego_output.png): ").strip()
        if not output_image:
            output_image = "stego_output.png"

        output_coords = input("Enter coordinates file path (default: coordinates.bin): ").strip()
        if not output_coords:
            output_coords = "coordinates.bin"

        print("\nEmbedding message...")
        result = embed_message_file(image_path, message, output_image, output_coords)

        print("\n✓ Embedding Complete!")
        print(f"  Stego image saved: {result['output_image']}")
        print(f"  Coordinates saved: {result['output_coords']}")
        print(f"  Message size: {result['message_size']} characters")
        print(f"  Bits embedded: {result['bits_embedded']}")
        print(f"  Salt (save this): {result['salt']}")
        print("\n  Note: Passphrase, salt, and coordinates file are required for extraction")

    except SteganographyError as e:
        print(f"\nEmbedding Error: {e}")
    except Exception as e:
        print(f"\nUnexpected Error: {e}")


def extract_menu():
    """Menu for extracting messages"""
    print("\n--- Extract Secret Message ---")
    print("1. Metadata Method")
    print("2. File-Based Method")
    print("3. Back to Main Menu")

    choice = input("\nSelect extraction method (1-3): ").strip()

    if choice == '1':
        extract_from_metadata()
    elif choice == '2':
        extract_from_file()
    elif choice == '3':
        return
    else:
        print("Invalid choice")


def extract_from_metadata():
    """Extract using metadata method"""
    try:
        stego_path = input("Enter stego image path: ").strip()
        if not os.path.exists(stego_path):
            print(f"Error: Stego image '{stego_path}' not found")
            return

        print("\nExtracting message...")
        message = extract_message_metadata(stego_path)

        print("\n✓ Extraction Complete!")
        print(f"\nExtracted Message:\n{'-'*60}\n{message}\n{'-'*60}")

    except SteganographyError as e:
        print(f"\nExtraction Error: {e}")
    except Exception as e:
        print(f"\nUnexpected Error: {e}")


def extract_from_file():
    """Extract using file-based method"""
    try:
        stego_path = input("Enter stego image path: ").strip()
        if not os.path.exists(stego_path):
            print(f"Error: Stego image '{stego_path}' not found")
            return

        coords_path = input("Enter coordinates file path: ").strip()
        if not os.path.exists(coords_path):
            print(f"Error: Coordinates file '{coords_path}' not found")
            return

        salt_hex = input("Enter salt (hex): ").strip()

        print("\nExtracting message...")
        message = extract_message_file(stego_path, coords_path, salt_hex)

        print("\n✓ Extraction Complete!")
        print(f"\nExtracted Message:\n{'-'*60}\n{message}\n{'-'*60}")

    except SteganographyError as e:
        print(f"\nExtraction Error: {e}")
    except Exception as e:
        print(f"\nUnexpected Error: {e}")


def main():
    """Main application loop"""
    print_banner()

    while True:
        print("\n--- Main Menu ---")
        print("1. Embed Secret Message")
        print("2. Extract Secret Message")
        print("3. About SRPD")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == '1':
            embed_menu()
        elif choice == '2':
            extract_menu()
        elif choice == '3':
            print_about()
        elif choice == '4':
            print("\nExiting SRPD Steganography Tool. Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please try again.")


def print_about():
    """Display information about SRPD"""
    about_text = """
About SRPD (Secure Random Pixel Distribution)
==============================================

SRPD is an enhanced image steganography technique that uses:

1. Secure Random Pixel Distribution: Messages are embedded in randomly
   selected pixel locations using cryptographically secure random number
   generation, making statistical detection more difficult.

2. LSB Embedding: Uses Least Significant Bit steganography to minimize
   visual artifacts in the stego image.

3. AES-GCM Encryption: Pixel location coordinates are encrypted using
   AES-GCM with authentication, providing both confidentiality and integrity.

4. Two Storage Methods:
   - Metadata Method (Primary): Stores encrypted coordinates in PNG metadata
   - File-Based Method (Secondary): Stores coordinates in a separate file

Features:
- High security through CSPRNG and AES-GCM encryption
- Minimal visual distortion (high PSNR values)
- Resistance to statistical steganalysis
- Key derivation using PBKDF2

For more information, refer to the published research paper included in
the repository.
"""
    print(about_text)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"\nFatal Error: {e}")
        sys.exit(1)

