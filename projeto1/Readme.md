# Projeto 1 – Introdução à Visão Computacional

## Sobre o projeto

Este projeto apresenta uma introdução ao processamento digital de imagens utilizando Python.

O código realiza a leitura de uma imagem JPEG, converte seu formato de cores de BGR para RGB e utiliza a biblioteca Matplotlib para exibi-la.

### Bibliotecas utilizadas

- **OpenCV (cv2):** leitura e processamento de imagens.
- **NumPy:** manipulação de arrays e matrizes.
- **Matplotlib:** visualização de imagens.

## Estrutura do projeto

```text
projetoVisaoComputacional/
│
├── projeto1.py
├── requirements.txt
├── README.md
└── naruto.jpeg.jpeg
```

## Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/Jjonasfernandes/Projetos-de-Vis-o-Computacional.git
```

### 2. Acesse a pasta do projeto

```bash
cd Projetos-de-Vis-o-Computacional
cd projeto1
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
python projeto1.py
```

## Objetivos de aprendizagem

- Compreender a representação digital de imagens.
- Conhecer as bibliotecas OpenCV, NumPy e Matplotlib.
- Realizar leitura e conversão de imagens.
- Compreender os espaços de cores RGB e BGR.