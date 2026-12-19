""" Aqui o objetivo é saltar a cada 10 pixels e percorrer as linhas, 10 pixels e percorrer as colunas
A cada salto é criado um quadradinho 5x5 (cor é opcional)
"""

import cv2

img = cv2.imread("naruto.jpeg")

for y in range(0, img.shape[0], 10):
    for x in range(0, img.shape[0], 10):
        img[y:y+5, x:x+5] = (255, 0, 255)

cv2.imshow("Nova imagem:", img)
cv2.waitKey(0)

#esse comando é apenas pra salvar a img modificada:
# cv2.imwrite("Imagem modificada:", img")