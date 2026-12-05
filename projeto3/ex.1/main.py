import cv2
import numpy as np

img = cv2.imread("LenaCinza.jpg")

if img is None:
    raise FileNotFoundError("Imagem não encontrada!")

cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Separar os canais de cores
azul = img.copy()
azul[:, :, 1] = 0  # Remover verde
azul[:, :, 2] = 0  # Remover vermelho

verde = img.copy()
verde[:, :, 0] = 0  # Remover azul
verde[:, :, 2] = 0  # Remover vermelho

vermelho = img.copy()
vermelho[:, :, 0] = 0  # Remover azul
vermelho[:, :, 1] = 0  # Remover verde

cv2.imshow("Escala de Cinza", cinza)
cv2.imshow("Escala Azul", azul)
cv2.imshow("Escala Vermelha", vermelho)
cv2.imshow("Escala Verde", verde)

cv2.waitKey(0)
cv2.destroyAllWindows()
