
import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("praia.jpg", cv2.IMREAD_COLOR)

if img is None:
    raise FileNotFoundError("Imagem praia.jpg não encontrada!")

# Separa os canais de cores
b, g, r = cv2.split(img)

plt.figure(figsize=(20, 8))

plt.subplot(1, 3, 1)
plt.imshow(r, cmap="gray")
plt.title("Red Channel")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(g, cmap="gray")
plt.title("Green Channel")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(b, cmap="gray")
plt.title("Blue Channel")
plt.axis("off")

plt.tight_layout()
plt.show()
