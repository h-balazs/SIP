import numpy as np
import matplotlib.pyplot as plt
from skimage.color import rgb2gray, rgb2hsv
from skimage.morphology import area_opening
from skimage.exposure import histogram
from skimage.filters import threshold_otsu

leaf = plt.imread("leaf.tif")

freq, bins = histogram(leaf)
plt.step(bins, freq/freq.sum())
plt.xlabel("Intensity")
plt.ylabel("Frequnecy")
plt.show()

fig, ax = plt.subplots(1, 3, figsize=(15,6))
ax[0].imshow(leaf, cmap="Reds")
ax[0].set_title("Red")
ax[1].imshow(leaf, cmap="Blues")
ax[1].set_title("Blue")
ax[2].imshow(leaf, cmap="Greens")
ax[2].set_title("Green")
plt.show()
