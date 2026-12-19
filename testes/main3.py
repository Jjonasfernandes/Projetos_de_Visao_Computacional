import cv2

img = cv2.imread("naruto.jpeg")

for y in range(0, img.shape[0]):
    for x in range(0, img.shape[1]):
        img[x, y] = (0, 0, 255) # vermelho

cv2.imshow("Imagem modificada:", img) #Gera um quadrado vermelho. Pode mudar a escala de cores paradentro dolaço para alterar a cor da janela
cv2.waitKey(0) 