from PIL import Image, ImageOps
image = Image.open("crow.jpg")
resized = image.resize((image.width // 3, image.height // 3))
resized.save("resized_photo.jpg")
flipped_h = ImageOps.mirror(image)
flipped_h.save("flipped_horizontal.jpg")

flipped_v = ImageOps.flip(image)
flipped_v.save("flipped_vertical.jpg")

print("Сохранены уменьшенное и отражённые изображения.")
