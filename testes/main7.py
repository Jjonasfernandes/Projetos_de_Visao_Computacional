# Fatiamento de imgm (SLICING)

import cv2
img = cv2.imread("naruto.jpeg")

# cria um retângulo azul em toda a imgem:
img[30:50, :] = (255, 0, 0)

# cria um quadrado vermelho:
img[100:150, 50:100] = (0, 0, 255)

# Cria um retangulo amarelo por toda a altura da imgem:
img[:, 200:220] = (0, 255, 255)

#Cria um retangulo verde da linha 150 a 300 nas colunas 250 a 350
img[150:300, 250:350] = (0, 255, 0)

#Cria um quadrado ciano da linha 150 a 300 nas colunas 250 a 350
img[300:400, 50:150] = (255, 255, 0)

#Cria um quadrado branco
img[250:350, 300:400] = (255, 255, 255)

#Cria um quadrado preto
img[70:170, 300: 450] = (0, 0, 0)

cv2.imshow("imgem alterada", img)
# cv2.imwrite("alterada.jpg", img) # usar se quiser salvar a img modificada
cv2.waitKey(0)