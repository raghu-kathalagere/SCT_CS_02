import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np
import os

# Load image and convert to NumPy array
def load_image(path):
    img = Image.open(path).convert('RGB')
    pixels = np.array(img)
    return img, pixels

# Save NumPy array as image
def save_image(pixels, path):
    img = Image.fromarray(pixels.astype('uint8'), 'RGB')
    img.save(path)

# Encryption operations
def xor_pixels(pixels, key=123):
    return pixels ^ key

def add_constant(pixels, value=50):
    return np.clip(pixels + value, 0, 255)

def swap_pixels(pixels):
    h, w, _ = pixels.shape
    for i in range(h):
        for j in range(0, w - 1, 2):
            pixels[i, j], pixels[i, j + 1] = pixels[i, j + 1], pixels[i, j]
    return pixels

# GUI setup
class ImageEncryptorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Encryptor")
        self.image_path = None
        self.original_img = None
        self.pixels = None

        # UI Elements
        self.label = tk.Label(root)
        self.label.pack()

        tk.Button(root, text="Choose Image", command=self.choose_image).pack(pady=5)
        tk.Button(root, text="XOR Encrypt", command=self.encrypt_xor).pack(pady=2)
        tk.Button(root, text="Add Constant", command=self.encrypt_add).pack(pady=2)
        tk.Button(root, text="Swap Pixels", command=self.encrypt_swap).pack(pady=2)

    def choose_image(self):
        path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp")])
        if path:
            self.image_path = path
            self.original_img, self.pixels = load_image(path)
            self.display_image(self.original_img)

    def display_image(self, img):
        img.thumbnail((400, 400))
        img_tk = ImageTk.PhotoImage(img)
        self.label.config(image=img_tk)
        self.label.image = img_tk

    def encrypt_and_save(self, encrypted_pixels, suffix):
        filename = os.path.splitext(os.path.basename(self.image_path))[0]
        out_path = f"{filename}_{suffix}.png"
        save_image(encrypted_pixels, out_path)
        messagebox.showinfo("Saved", f"Encrypted image saved as {out_path}")
        self.display_image(Image.open(out_path))

    def encrypt_xor(self):
        if self.pixels is not None:
            encrypted = xor_pixels(self.pixels.copy(), key=77)
            self.encrypt_and_save(encrypted, "xor")

    def encrypt_add(self):
        if self.pixels is not None:
            encrypted = add_constant(self.pixels.copy(), value=40)
            self.encrypt_and_save(encrypted, "add")

    def encrypt_swap(self):
        if self.pixels is not None:
            encrypted = swap_pixels(self.pixels.copy())
            self.encrypt_and_save(encrypted, "swap")

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = ImageEncryptorApp(root)
    root.mainloop()