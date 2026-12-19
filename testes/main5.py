import cv2

img = cv2.imread("naruto.jpeg")

for y in range(0, img.shape[0], 1):
    for x in range(0, img.shape[1], 1):
        img[y, x] = (0, (x*y)%256, 0)

cv2.imshow("Imagem modificada", img)
cv2.waitKey(0)