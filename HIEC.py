from PIL import Image
import pillow_heif
import os

pillow_heif.register_heif_opener()

input_folder = r"path\to\file"
output_folder = r"path\to\file"

os.makedirs(output_folder, exist_ok=True)

for file in os.listdir(input_folder):
    if file.lower().endswith(".heic"):
        input_path = os.path.join(input_folder, file)
        output_path = os.path.join(
            output_folder,
            os.path.splitext(file)[0] + ".png"
        )

        image = Image.open(input_path)
        image.save(output_path, "PNG")

        print(f"Converted: {file}")

print("All files converted!")