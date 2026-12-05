import cv2
import matplotlib.pyplot as plt

img = cv2.imread("naruto.jpeg")

if img is None:
    raise FileNotFoundError("Imagem não encontrada!")

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Imagem 1
plt.subplot(1, 2, 1)
plt.imshow(img)
plt.title("Original (BGR)")
plt.axis("off")

# Imagem 2
plt.subplot(1, 2, 2)
plt.imshow(img_rgb)
plt.title("Corrigida (RGB)")
plt.axis("off")

# Ajusta o espaçamento automático e exibe
plt.tight_layout()
plt.show()
