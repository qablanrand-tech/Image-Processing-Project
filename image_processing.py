from PIL import Image
import os

input_folder = "images"
output_folder = "output"

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

images = ["cat.jpg","flower.jpg","tree.jpg"]
for image_name in images:

    image_path = os.path.join(input_folder, image_name)
    img = Image.open(image_path)

    print("Image Name:", image_name)
    print("Image Size:", img.size)
    print("Image Format:", img.format)

    gray_image = img.convert("L")

    resized_image = gray_image.resize((300, 300))

    output_path = os.path.join(output_folder, image_name)
    resized_image.save(output_path)

    print("Image saved successfully!")
    print("------------------------")
print("All images processed successfully!")
