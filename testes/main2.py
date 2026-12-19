import cv2

img = cv2.imread("naruto.jpeg")
(b, g, r) = img[0, 0]

print("O pixel (0, 0) tem as seguintes cores: ")
print('Vermelho: ', r, ', verde: ', g, ', azul: ', b)