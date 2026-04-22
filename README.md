# SRPD: Secure Random Pixel Distribution Steganography

**Paper:** [Enhanced Image Steganography Using Secure Random Pixel Distribution](https://onlinelibrary.wiley.com/doi/10.1002/spy2.70186)
*Published in the Journal of Security and Privacy*

Hi! I'm Abhishek Kumar, the lead author of this research. I've put together this repository to share the code for our Secure Random Pixel Distribution (SRPD) method. This is the official implementation from our paper. It combines secure random pixel selection with LSB (Least Significant Bit) embedding and AES-GCM encryption for higher security and minimal visual distortion.

## What's in here?

- The core SRPD algorithm for secure pixel selection via CSPRNG
- Clean LSB steganography logic that preserves image quality (PSNR > 50 dB)
- AES-GCM encryption for the pixel coordinates
- Two methods to store coordinates: inside the PNG's metadata (which I'd strongly recommend) or in a separate file.

## Getting Started

1. Clone this repo:
   ```shell
   git clone https://github.com/highabhi/srpd.git
   cd srpd
   ```
2. Install the requirements:
   ```shell
   pip install -r requirements.txt
   ```

## How to run it

I wrote a simple interactive script so it's easy to test out. Just run:

```shell
python main.py
```

It'll open up a menu where you can embed or extract messages, or just test the capacity of an image. You'll need to provide a passphrase when hiding data so it's encrypted securely. Make sure you don't lose your passphrase or salt, since the extraction won't work without them!

## Heads up

The outputs and test images are stored in the `in/` and `out/` folders. If you have any questions or find any bugs, feel free to open an issue or pull request!
