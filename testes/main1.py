import cv2

img = cv2.imread('naruto.jpeg')

# Leitura da imagem com a função imread()
print("Largura em pixels: ", end='')
print(img.shape[1]) # largura da imagem
print("Altura da imagem: ", end='')
print(img.shape[0]) # altura da imagem
print("Quantidade de canais:", end='')
print(img.shape[2]) 

# Mostrar a img com a função imshow()
cv2.imshow("Nome da janela", img)
cv2.waitKey(0) # espera pressionar qualquer tecla

cv2.imwrite("Saida.jpg", img)