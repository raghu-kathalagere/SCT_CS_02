# Image Encryptor 🖼️🔒

A simple Python GUI application to apply basic encryption-style transformations to images. Built with Tkinter for the interface, Pillow (PIL) for image handling, and NumPy for fast pixel operations.

## Features
- XOR-based pixel transformation (custom key) ⚙️
- Constant addition to pixel values (brightness-like shift) ➕
- Adjacent pixel swapping (rearrangement) 🔀
- Live preview in the GUI and automatic saving of encrypted output
- Supports PNG, JPG, JPEG, BMP

## Quick start

1. Install dependencies (Windows):
```bash
pip install pillow numpy
```

2. Run the app:
```bash
python app.py
```

3. In the GUI:
- Click "Choose Image" and select an image file.
- Use "XOR Encrypt", "Add Constant", or "Swap Pixels" to create and save encrypted images.
- Encrypted files are saved next to the script as `<originalname>_xor.png`, `<originalname>_add.png`, or `<originalname>_swap.png`.

## Encryption methods (short)
- XOR: Bitwise XOR applied to RGB channels (in code default key = 77). Good for reversible simple obfuscation.
- Add Constant: Adds a fixed value to each channel and clips to [0,255]. Alters brightness and color.
- Swap Pixels: Swaps each pair of horizontal neighbor pixels, scrambling spatial order.

## Project structure
- app.py — Main GUI and image-processing logic
- README.md — This document

## Notes
- This project demonstrates image processing and basic obfuscation techniques; it is not meant for production-grade cryptography.
- Works offline and on Windows (tested with Python 3.8+).

## License
MIT — feel free to use, modify, and learn from the code.

Enjoy exploring image transformations!
MIT — feel free to use, modify, and learn from the code.

Enjoy exploring image transformations! ✨
