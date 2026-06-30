import os
import shutil

# Source folder
source_folder = "source_images"

# Destination folder
destination_folder = "jpg_images"

# Create destination folder if it doesn't exist
os.makedirs(destination_folder, exist_ok=True)

# Move all .jpg files
for file in os.listdir(source_folder):
    if file.lower().endswith(".jpg"):
        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(destination_folder, file)

        shutil.move(source_path, destination_path)
        print(f"Moved: {file}")

print("All JPG files moved successfully!")