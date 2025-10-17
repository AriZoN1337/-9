from PIL import Image, ImageDraw, ImageFont
import os

input_folder = "images_9_4"  # ← сюда положи свои изображения
output_folder = "watermarked"
os.makedirs(output_folder, exist_ok=True)

try:
    font = ImageFont.truetype("arial.ttf", 36)
except:
    font = ImageFont.load_default()

for file in os.listdir(input_folder):
    if file.lower().endswith((".jpg", ".png")):
        path = os.path.join(input_folder, file)
        image = Image.open(path).convert("RGBA")
        watermark_text = "© Watermark"

        txt_layer = Image.new("RGBA", image.size, (255, 255, 255, 0))
        draw = ImageDraw.Draw(txt_layer)

        text_width, text_height = draw.textsize(watermark_text, font=font)
        position = (image.width - text_width - 10, image.height - text_height - 10)

        draw.text(position, watermark_text, font=font, fill=(255, 255, 255, 100))

        watermarked = Image.alpha_composite(image, txt_layer).convert("RGB")
        watermarked.save(f"{output_folder}/watermarked_{file}")

        print(f"Водяной знак добавлен: {file}")
