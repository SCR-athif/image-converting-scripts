from PIL import Image
import os

input_folder = r"path\to\file"
output_folder = r"path\to\file"

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.lower().endswith(".png"):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)

        img = Image.open(input_path)

        img.save(
            output_path,
            optimize=True,
            compress_level=9
        )

        original_size = os.path.getsize(input_path) / (1024 * 1024)
        compressed_size = os.path.getsize(output_path) / (1024 * 1024)

        print(
            f"{filename}: "
            f"{original_size:.2f} MB -> "
            f"{compressed_size:.2f} MB"
        )

print("All PNG files compressed successfully!")