import matplotlib.pyplot as plt
from PIL import Image, ImageEnhance, ImageOps

img = Image.open("04_data/captured_images/input.jpg")
img = img.convert("RGB")

img_rotated = img.rotate(90)

enhancer = ImageEnhance.Brightness(img)
img_brightness = enhancer.enhance(0.5)
img_contrasted = ImageEnhance.Contrast(img).enhance(1.5)

img_flip = ImageOps.mirror(img)
img_equlized = ImageOps.equalize(img)

fig, ax = plt.subplots(2, 3, figsize=(20, 10))

ax[0,0].imshow(img)
ax[0,0].axis('off')
ax[0,0].set_title("Original")

ax[0,1].imshow(img_rotated)
ax[0,1].axis('off')
ax[0,1].set_title("Rotated 90")

ax[0,2].imshow(img_brightness)
ax[0,2].axis('off')
ax[0,2].set_title("Brightness")

ax[1,0].imshow(img_flip)
ax[1,0].axis('off')
ax[1,0].set_title("Flip")

ax[1,1].imshow(img_contrasted)
ax[1,1].axis('off')
ax[1,1].set_title("Contrasted")

ax[1,2].imshow(img_equlized)
ax[1,2].axis('off')
ax[1,2].set_title("Equlized")

plt.show()

img_rotated.save("./img_rotated.jpg")
img_brightness.save("./img_brightness.jpg")
img_flip.save("./img_flip.jpg")
img_contrasted.save("./img_contrasted.jpg")
img_equlized.save("./img_equlized.jpg")

print("이미지 저장이 잘 됐습니다.")