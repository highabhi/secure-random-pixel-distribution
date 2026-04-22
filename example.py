from metadata_handler import embed_message_metadata, extract_message_metadata

def main():
    print("SRPD Example - Metadata Method")
    print("=" * 60)

    print("\n1. Embedding message...")
    result = embed_message_metadata(
        image_path='in/in1.jpg',
        message='This is a secret message hidden using SRPD!',
        output_path='out/out1.png',  # Auto-named: in1.jpg -> out1.png
        passphrase='my_secure_password'
    )

    print(f"   ✓ Stego image: {result['output_path']}")
    print(f"   ✓ Message size: {result['message_size']} characters")
    print(f"   ✓ Salt: {result['salt']}")
    print(f"   ⚠ Save the salt and passphrase for extraction!")

    print("\n2. Extracting message...")
    message = extract_message_metadata(
        stego_image_path='out/out1.png',
        passphrase='my_secure_password'
    )

    print(f"   ✓ Extracted: \"{message}\"")
    print("\n" + "=" * 60)
    print("Example completed successfully!")

if __name__ == "__main__":
    main()

