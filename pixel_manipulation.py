from PIL import Image
import os

def create_test_image(filename):
    # This automatically creates a basic 100x100 red square to test with 
    # so you don't have to hunt for files on your phone!
    img = Image.new('RGB', (100, 100), color = 'red')
    img.save(filename)
    print(f"Created a test image named: {filename}")

def process_image(image_path, output_path, key, mode):
    try:
        # Check if the image exists. If not, auto-generate one.
        if not os.path.exists(image_path):
            print(f"Could not find {image_path}...")
            create_test_image(image_path)

        # Open the image and load the pixels
        img = Image.open(image_path)
        pixels = img.load()
        width, height = img.size

        # Loop through every pixel
        for x in range(width):
            for y in range(height):
                current_pixel = pixels[x, y]
                new_pixel = []
                
                # Apply the math operation to the RGB values
                for value in current_pixel:
                    if mode == "encrypt":
                        new_value = (value + key) % 256
                    elif mode == "decrypt":
                        new_value = (value - key) % 256
                    new_pixel.append(new_value)
                    
                # Save the new pixel
                pixels[x, y] = tuple(new_pixel)

        # Save the final image
        img.save(output_path)
        print(f"Success! {mode.capitalize()}ed image saved as: {output_path}")

    except Exception as e:
        print(f"An error occurred: {e}")

# ==========================================
# THE EXECUTION COMMANDS
# ==========================================
print("Starting Image Encryption Tool...\n")

# 1. This line encrypts the image by adding 50 to the color values
process_image("input_image.jpg", "encrypted_image.png", key=50, mode="encrypt")

# 2. This line decrypts the image by subtracting 50 to prove it is reversible
process_image("encrypted_image.png", "decrypted_image.png", key=50, mode="decrypt")

print("\nTask finished successfully!")
