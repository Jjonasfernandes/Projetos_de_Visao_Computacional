# Projeto 2 – Reprodução de Vídeo com OpenCV

## Sobre o projeto

Este projeto apresenta uma introdução ao processamento de vídeos utilizando Python e a biblioteca OpenCV.

O código realiza a leitura e reprodução do vídeo do gol de Mesut Özil, marcado em 2017, utilizando a função `cv2.VideoCapture()`.

Durante a execução, o vídeo é lido quadro a quadro (*frames*) e exibido em uma janela. A reprodução pode ser interrompida pressionando a tecla `Q`.

## Bibliotecas utilizadas

- **OpenCV (cv2):** captura, leitura e reprodução de vídeos.

## Estrutura do projeto

```text
projeto2/
│
├── main.py
├── requirements.txt
├── README.md
└── golpuskasOzil.mp4
```

## Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/Jjonasfernandes/Projetos-de-Vis-o-Computacional.git
```

### 2. Acesse a pasta do projeto

```bash
cd projeto2
```

### 3. (Opcional) Crie um ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente virtual:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux/macOS:**
```bash
source .venv/bin/activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Execute o código

```bash
python main.py
```

Para encerrar a reprodução, pressione a tecla `Q` na janela do vídeo.

## Funcionamento do código

- `cv2.VideoCapture()`: abre o arquivo de vídeo para leitura.
- `captura.read()`: captura cada frame do vídeo.
- `cv2.imshow()`: exibe os frames em uma janela.
- `cv2.waitKey(25)`: aguarda 25 milissegundos entre as atualizações e verifica se alguma tecla foi pressionada.
- `cv2.VideoCapture.release()`: libera o recurso de captura.
- `cv2.destroyAllWindows()`: fecha as janelas abertas pelo OpenCV.

## Objetivos de aprendizagem

- Compreender a estrutura de vídeos digitais.
- Entender o conceito de frames.
- Utilizar OpenCV para leitura e reprodução de vídeos.
- Conhecer os mecanismos de captura e exibição de imagens em sequência.
- Aprender a controlar a reprodução de vídeos por meio de eventos do teclado.