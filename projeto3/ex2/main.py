import cv2
import numpy as np
import matplotlib.pyplot as plt

# Carregar imagem
img = cv2.imread("lena.jpeg")

if img is None:
    raise FileNotFoundError("Imagem não encontrada!")

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

azul = img_rgb.copy()
azul[:, :, 1] = 0
azul[:, :, 2] = 0

vermelho = img_rgb.copy()
vermelho[:, :, 0] = 0
vermelho[:, :, 1] = 0

verde = img_rgb.copy()
verde[:, :, 0] = 0
verde[:, :, 2] = 0

plt.figure(figsize=(10, 8)) # Criar uma janela com quatro imagens

plt.subplot(2, 2, 1)
plt.imshow(cinza, cmap="gray")
plt.title("Escala de Cinza")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.imshow(azul)
plt.title("Escala Azul")
plt.axis("off")

plt.subplot(2, 2, 3)
plt.imshow(vermelho)
plt.title("Escala Vermelha")
plt.axis("off")

plt.subplot(2, 2, 4)
plt.imshow(verde)
plt.title("Escala Verde")
plt.axis("off")

plt.tight_layout()
plt.show()
