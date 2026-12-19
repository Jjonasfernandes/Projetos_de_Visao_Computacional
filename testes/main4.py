import cv2
img = cv2.imread("naruto.jpeg")

for y in range(0, img.shape[0]): # percorre linhas
    for x in range (0, img.shape[1]):
        img[x, y] = (x%256, y%256, x%256)

cv2.imshow("imagem modificada", img)
cv2.waitKey(0)
