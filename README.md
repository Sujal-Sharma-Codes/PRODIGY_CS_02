# PRODIGY_CS_02
# Image Encryption via Pixel Manipulation 🔐🖼️

This repository contains a simple Python tool developed to encrypt and decrypt images using basic pixel manipulation techniques. This project was completed as **Task 02** for the Cyber Security Internship at **[Prodigy InfoTech](https://prodigyinfotech.dev/)**.

## 📝 Project Overview
The script secures visual data by directly altering an image's underlying pixels. It iterates through the image's matrix and applies a basic mathematical operation (adding a key value) to the RGB values of every single pixel, rendering the image scrambled and unrecognizable. To decrypt the image, the program reverses the mathematical operation (subtracting the key) to restore the original pixel values.

## ✨ Features
- **Encryption & Decryption:** Seamlessly scrambles and unscrambles image data.
- **Lossless PNG Support:** Saves encrypted images as `.png` files to prevent compression-related data loss, ensuring perfect decryption.
- **Auto-Test Generation:** Automatically generates a test image if a custom input image is not found in the directory.

## 🛠️ Prerequisites
To run this script, you need Python installed on your system along with the Pillow library. Install it using pip:

```bash
pip install pillow
```

## 🚀 Usage
1. Place a test image named `input_image.jpg` in the same directory as the script. (If you do not have one, the script will create a basic test block for you).
2. Run the Python script:
   ```bash
   python image_encryption.py
   ```
3. The script will output two new files in your directory:
   - `encrypted_image.png` (The scrambled result)
   - `decrypted_image.png` (The restored original image)

## 🙏 Acknowledgments
- **Prodigy InfoTech:** For providing the internship and project parameters.
- Built using the **Python Imaging Library (Pillow)**.
