"""
SRPD: Secure Random Pixel Distribution Steganography
Main application entry point with method selection
"""

import os
import sys
from getpass import getpass

from srpd_core import SteganographyError
from metadata_handler import embed_message_metadata, extract_message_metadata
from file_handler import embed_message_file, extract_message_file
from image_utils import display_capacity_report


def print_banner():
    """Display application banner"""
    print("\n" + "="*70)
    print("  SRPD: Secure Random Pixel Distribution Steganography")
    print("  Enhanced Image Steganography Implementation")
    print("="*70)


def choose_method():
    """Let user choose embedding method"""
    print("\n--- Select Embedding Method ---")
    print("1. Metadata Method (Recommended)")
    print("   • Coordinates stored in PNG metadata")
    print("   • Single file output")
    print("   • Easier to manage")
    print()
    print("2. File-Based Method")
    print("   • Coordinates in separate encrypted file")
    print("   • Two-file output")
    print("   • Traditional approach")
    print()

    while True:
        choice = input("Choose method (1 or 2): ").strip()
        if choice in ['1', '2']:
            return choice
        print("Invalid choice. Please enter 1 or 2.")


def embed_message():
    """Embed a message in an image"""
    print("\n" + "="*70)
    print("EMBED SECRET MESSAGE")
    print("="*70)


    image_path = input("\nEnter input image path: ").strip()
    if not os.path.exists(image_path):
        print(f"✗ Error: Image file '{image_path}' not found")
        return


    print("\nChecking image capacity...")
    display_capacity_report(image_path)

    message = input("\nEnter secret message: ").strip()
    if not message:
        print("✗ Error: Message cannot be empty")
        return


    method = choose_method()

    try:
        if method == '1':
            # Metadata method
            output_path = input("\nEnter output image path (default: out/stego.png): ").strip()
            if not output_path:
                output_path = "out/stego.png"


            os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else 'out', exist_ok=True)

            print("\nEmbedding message using Metadata Method...")
            result = embed_message_metadata(image_path, message, output_path)

            print("\n" + "="*70)
            print("✓ EMBEDDING SUCCESSFUL (Metadata Method)")
            print("="*70)
            print(f"Stego image: {result['output_path']}")
            print(f"Message size: {result['message_size']} characters")
            print(f"Bits embedded: {result['bits_embedded']}")
            print(f"\nSalt (SAVE THIS): {result['salt']}")
            print("\n⚠ IMPORTANT: Save your passphrase to extract the message!")
            print("="*70)

        else:
            # File-based method
            # Auto-generate output filename based on input image
            input_basename = os.path.basename(image_path)
            input_name, input_ext = os.path.splitext(input_basename)

            # Replace 'in' prefix with 'out' if present, otherwise prepend 'out_'
            if input_name.startswith('in'):
                output_name = 'out' + input_name[2:]
            else:
                output_name = 'out_' + input_name

            # Preserve original extension or use PNG
            output_ext = input_ext if input_ext else '.png'
            default_output_image = f"out/{output_name}{output_ext}"
            default_output_coords = f"out/{output_name}_coords.bin"

            output_image = input(f"\nEnter output image path (default: {default_output_image}): ").strip()
            if not output_image:
                output_image = default_output_image

            output_coords = input(f"Enter coordinates file path (default: {default_output_coords}): ").strip()
            if not output_coords:
                output_coords = default_output_coords


            os.makedirs(os.path.dirname(output_image) if os.path.dirname(output_image) else 'out', exist_ok=True)

            print("\nEmbedding message using File-Based Method...")
            result = embed_message_file(image_path, message, output_image, output_coords)

            print("\n" + "="*70)
            print("✓ EMBEDDING SUCCESSFUL (File-Based Method)")
            print("="*70)
            print(f"Stego image: {result['output_image']}")
            print(f"Coordinates file: {result['output_coords']}")
            print(f"Message size: {result['message_size']} characters")
            print(f"Bits embedded: {result['bits_embedded']}")
            print(f"\nSalt (SAVE THIS): {result['salt']}")
            print("\n⚠ IMPORTANT: Save your passphrase, salt, and coordinates file!")
            print("="*70)

    except SteganographyError as e:
        print(f"\n✗ Embedding Error: {e}")
    except Exception as e:
        print(f"\n✗ Unexpected Error: {e}")


def extract_message():
    """Extract a message from a stego image"""
    print("\n" + "="*70)
    print("EXTRACT SECRET MESSAGE")
    print("="*70)


    method = choose_method()

    try:
        if method == '1':
            # Metadata method
            stego_path = input("\nEnter stego image path: ").strip()
            if not os.path.exists(stego_path):
                print(f"✗ Error: Stego image '{stego_path}' not found")
                return

            print("\nExtracting message using Metadata Method...")
            message = extract_message_metadata(stego_path)

            print("\n" + "="*70)
            print("✓ EXTRACTION SUCCESSFUL")
            print("="*70)
            print(f"\nExtracted Message:")
            print("-"*70)
            print(message)
            print("-"*70)

        else:
            # File-based method
            stego_path = input("\nEnter stego image path: ").strip()
            if not os.path.exists(stego_path):
                print(f"✗ Error: Stego image '{stego_path}' not found")
                return

            coords_path = input("Enter coordinates file path: ").strip()
            if not os.path.exists(coords_path):
                print(f"✗ Error: Coordinates file '{coords_path}' not found")
                return

            salt_hex = input("Enter salt (hex string): ").strip()
            if not salt_hex:
                print("✗ Error: Salt is required")
                return

            print("\nExtracting message using File-Based Method...")
            message = extract_message_file(stego_path, coords_path, salt_hex)

            print("\n" + "="*70)
            print("✓ EXTRACTION SUCCESSFUL")
            print("="*70)
            print(f"\nExtracted Message:")
            print("-"*70)
            print(message)
            print("-"*70)

    except SteganographyError as e:
        print(f"\n✗ Extraction Error: {e}")
    except Exception as e:
        print(f"\n✗ Unexpected Error: {e}")


def check_capacity():
    """Check image capacity"""
    print("\n" + "="*70)
    print("CHECK IMAGE CAPACITY")
    print("="*70)

    image_path = input("\nEnter image path: ").strip()
    if not os.path.exists(image_path):
        print(f"✗ Error: Image file '{image_path}' not found")
        return

    display_capacity_report(image_path)


def show_about():
    """Display information about SRPD"""
    about_text = """
═══════════════════════════════════════════════════════════════════
ABOUT SRPD
═══════════════════════════════════════════════════════════════════

SRPD (Secure Random Pixel Distribution) is an enhanced image 
steganography technique that provides:

ALGORITHM FEATURES:
• Secure Random Pixel Distribution using CSPRNG
• LSB (Least Significant Bit) steganography
• AES-GCM authenticated encryption for coordinates
• PBKDF2 key derivation from passphrase
• High PSNR values (minimal visual distortion)
• Resistance to statistical steganalysis

TWO EMBEDDING METHODS:

1. Metadata Method (Recommended)
   - Encrypted coordinates stored in PNG metadata
   - Single file output (convenient)
   - Easier to share and manage
   - Automatic salt storage

2. File-Based Method
   - Coordinates stored in separate encrypted file
   - Two-file output (stego image + coordinates)
   - More traditional approach
   - Manual salt management required

SECURITY COMPONENTS:
• CSPRNG: Cryptographically secure random pixel selection
• AES-256-GCM: Authenticated encryption with integrity check
• PBKDF2: Secure key derivation from passphrase
• Authentication Tags: Prevent tampering detection

RESEARCH BACKGROUND:
This implementation is based on the published research:
"Enhanced Image Steganography Using Secure Random Pixel Distribution"
Published in Security and Privacy, 2026

For more details, see README.md and the included research paper.
═══════════════════════════════════════════════════════════════════
"""
    print(about_text)


def main():
    """Main application loop"""
    print_banner()

    while True:
        print("\n" + "="*70)
        print("MAIN MENU")
        print("="*70)
        print("1. Embed Secret Message")
        print("2. Extract Secret Message")
        print("3. Check Image Capacity")
        print("4. About SRPD")
        print("5. Exit")
        print("="*70)

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == '1':
            embed_message()
        elif choice == '2':
            extract_message()
        elif choice == '3':
            check_capacity()
        elif choice == '4':
            show_about()
        elif choice == '5':
            print("\n" + "="*70)
            print("Thank you for using SRPD Steganography!")
            print("="*70 + "\n")
            sys.exit(0)
        else:
            print("\n✗ Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n" + "="*70)
        print("Program interrupted by user. Exiting...")
        print("="*70 + "\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Fatal Error: {e}")
        sys.exit(1)

