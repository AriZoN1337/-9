from PIL import Image
image = Image.open("crow.jpg")
image.show()
print("Размер (width x height):", image.size)
print("Формат изображения:", image.format)
print("Цветовая модель:", image.mode)
