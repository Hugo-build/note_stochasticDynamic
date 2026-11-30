from PIL import Image
import os

# print(os.getcwd())
images = []

# Open image files and save as animated gif
for i in range(1, 5):
    image = Image.open("Figs/Picture {}.png".format(i))
    images.append(image)

image.save("output.gif", save_all=True, append_images=images[0:], duration=500, loop=0)
    
