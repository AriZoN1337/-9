import os
from PIL import Image, ImageFilter

input_folder = "images_9_3"  # ← твоя папка с исходными файлами
output_folder = "filtered_images"
os.makedirs(output_folder, exist_ok=True)

for i in range(1, 4):
    filename = f"{i}.jpg"
    input_path = os.path.join(input_folder, filename)
    try:
        image = Image.open(input_path)
        filtered = image.filter(ImageFilter.CONTOUR)  # любой фильтр, кроме размытия
        output_path = os.path.join(output_folder, f"filtered_{i}.jpg")
        filtered.save(output_path)
        print(f"{filename} обработан.")
    except FileNotFoundError:
        print(f"{filename} не найден.")

