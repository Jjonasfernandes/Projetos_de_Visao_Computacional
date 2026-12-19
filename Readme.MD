# Visão Computacional com Python e OpenCV

Este repositório documenta minha jornada prática de estudos em **Visão Computacional**. Aqui você encontrará códigos, experimentos e projetos desenvolvidos em **Python**, utilizando principalmente a biblioteca **OpenCV** além de integrações (até então futuras) com outras bibliotecas.
O objetivo é construir um guia de referência prático, evoluindo desde a manipulação básica de pixels até técnicas avançadas de detecção, rastreamento e estimativa de pose.

---

##  Tecnologias Utilizadas

* **Linguagem:** Python 3.x
* **Biblioteca Principal:** OpenCV (`opencv-python`)
* **Manipulação de Dados/Matrizes:** NumPy
* **Visualização:** Matplotlib
* **Deep Learning & Modelos Pré-treinados:** TensorFlow (ainda vou aprender)

---

##  Roteiro de Estudos e Projetos

Abaixo está a trilha de tópicos abordados neste repositório, organizada por nível de complexidade:

###  Fundamentos e Manipulação
* [ ] **01. Primeiros passos com imagens:** Leitura, exibição, salvamento e compreensão da estrutura de matrizes/canais de cores (RGB, BGR, Escala de Cinza).
* [ ] **02. Manipulação básica de imagens:** Recorte (*cropping*), redimensionamento (*resizing*), rotação, espelhamento e operações aritméticas/lógicas.
* [ ] **03. Anotação de imagem:** Desenho de formas geométricas (linhas, círculos, retângulos) e inserção de textos sobre imagens.
* [ ] **04. Aprimoramento de imagem:** Ajuste de brilho, contraste, equalização de histograma e limiarização (*thresholding*).

###  Vídeo e Processamento Intermediário
* [ ] **05. Acessando a câmera:** Captura e processamento de frames em tempo real via webcam ou streams de vídeo.
* [ ] **06. Escrita de vídeo:** Gravação e exportação de vídeos processados utilizando diferentes codecs (`VideoWriter`).
* [ ] **07. Filtragem de imagens:** Suavização (*blur*), redução de ruído, detecção de bordas (Sobel, Canny) e operações morfológicas.

###  Fotografia Computacional e Geometria
* [ ] **08. Características e alinhamento da imagem:** Detecção de pontos-chave (*keypoints* com ORB, SIFT) e homografia para alinhamento de documentos/imagens.
* [ ] **09. Panorama:** Costura de múltiplas imagens (*image stitching*) para criação de fotos panorâmicas.
* [ ] **10. HDR (High Dynamic Range):** Fusão de imagens com diferentes exposições para equilibrar luz e sombra.

###  Visão Computacional Avançada e Deep Learning
* [ ] **11. Rastreamento de objetos:** Algoritmos de *object tracking* (CSRT, KCF, MOSSE) em sequências de vídeo.
* [ ] **12. Detecção de Rosto:** Identificação facial utilizando Haar Cascades e redes neurais (DNN module do OpenCV).
* [ ] **13. Detecção de Objetos do TensorFlow:** Integração de modelos pré-treinados (SSD, MobileNet) para detecção e classificação de múltiplas classes.
* [ ] **14. Estimativa de pose usando OpenPose:** Detecção de pontos-chave do corpo humano (*human pose estimation*) em imagens e vídeos.

---

##  Estrutura do Repositório

```text
├── projeto1/
|  |── requirements.txt     # Dependências do projeto
|
├── projeto2/
|  ├── requirements.txt     # Dependências do projeto
|
└── README.md
└── opencv_iniciantes.pdf
└── python-version

```

---

##  Como Executar os Projetos

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/Jjonasfernandes/Projetos_de_Visao_Computacional.git
   cd projetos_de_visao_computacional
   ```

2. **Crie e ative um ambiente virtual (opcional, mas recomendado):**
   ```bash
   python -m venv venv
   # No Windows:
   venv\Scripts\activate
   # No Linux/Mac:
   source venv/bin/activate
   ```

3. **Instale as dependências apenas dos projetos que for clonar ou fazer, no arquivo requirements.txt**


4. **Navegue até a pasta do projeto desejado e execute o script:**
   ```bash
   cd projeto1.py
   python main.py
   ```

---

##  Contribuições e Contato

Este é um repositório de aprendizado contínuo. Sugestões, correções e dicas são sempre bem-vindas!

* **LinkedIn:** [Jonas Fernandes](https://www.linkedin.com/in/josejsfernandes/?locale=pt-BR)
* **GitHub:** [@Jonas Fernandes](https://github.com/Jjonasfernandes)
