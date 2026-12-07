import os
from PIL import Image

folder_path = r'F:\GitHub\trialsite\img\media'

for filename in os.listdir(folder_path):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
        file_path = os.path.join(folder_path, filename)
        with Image.open(file_path) as img:
            img.save(file_path, optimize=True)

print("Compression complete!")