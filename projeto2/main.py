import cv2
captura = cv2.VideoCapture("golpuskasOzil.mp4")

while True:
    ret, frame = captura.read()
    print(frame)
    cv2.imshow('Gol Puskás do Ozil', frame)

    if cv2.waitKey(25) & 0xFF==ord('q'):
        break

captura.release()
cv2.destroyAllWindows()