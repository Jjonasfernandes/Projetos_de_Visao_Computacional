import cv2
from utils import get_limits

# Inicializa a captura de vídeo da webcam.
# O parâmetro 0 indica a webcam padrão do computador.
cap = cv2.VideoCapture(0)

# Verifica se a webcam foi aberta corretamente.
if not cap.isOpened():
    raise Exception("Erro ao abrir a webcam.")

# Obtém os dois intervalos HSV utilizados para detectar a cor vermelha.
# O vermelho possui dois intervalos porque o Hue no espaço HSV é circular.
lower_red1, upper_red1, lower_red2, upper_red2 = get_limits()

# Loop principal da aplicação.
while True:

    # Captura um frame da webcam.
    ret, frame = cap.read()

    # Se não conseguiu capturar o frame, encerra o programa.
    if not ret:
        break

    # Converte a imagem do formato BGR (OpenCV)
    # para HSV, que facilita a segmentação por cor.
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Cria uma máscara para o primeiro intervalo do vermelho.
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)

    # Cria uma máscara para o segundo intervalo do vermelho.
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    # Junta as duas máscaras em uma única imagem.
    mask = mask1 + mask2

    # Procura os contornos dos objetos presentes na máscara.
    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # Percorre todos os contornos encontrados.
    for contour in contours:

        # Ignora pequenos ruídos presentes na imagem.
        if cv2.contourArea(contour) > 500:

            # Obtém o menor retângulo que envolve o objeto.
            x, y, w, h = cv2.boundingRect(contour)

            # Desenha um retângulo verde ao redor do objeto detectado.
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

    # Exibe a máscara (objetos detectados em branco).

    # Exibe a imagem original com os retângulos desenhados.
    cv2.imshow("Deteccao de Objetos Vermelhos", frame)

    # Encerra o programa ao pressionar a tecla 'q'.
    key = cv2.waitKey(1)

    if key == ord("q"):
        break

# Libera a webcam.
cap.release()

# Fecha todas as janelas abertas pelo OpenCV.
cv2.destroyAllWindows()