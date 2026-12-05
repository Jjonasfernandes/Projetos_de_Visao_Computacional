# Projeto 3 – Processamento de Imagens e Separação de Canais de Cores

## Sobre o projeto

Este projeto apresenta conceitos básicos de Processamento Digital de Imagens utilizando Python, OpenCV, NumPy e Matplotlib.

O objetivo é carregar uma imagem e gerar diferentes versões a partir da manipulação dos canais de cores, permitindo visualizar a imagem em escala de cinza e nos canais azul, vermelho e verde.

O projeto está dividido em dois exercícios, que apresentam maneiras diferentes de exibir os resultados.

## Estrutura do projeto

```text
projeto3/
│
├── ex1/
│   ├── main.py
│   ├── lena.jpeg
│
│
├── ex2/
│   ├── main.py
│   ├── lena.jpeg
│── requirements.txt
|
└── README.md
```

## Exercícios

### Exercício 1 – Exibição em janelas separadas

O primeiro exercício utiliza a biblioteca OpenCV para carregar e processar uma imagem, gerando quatro versões:

- Escala de cinza (*Grayscale*);
- Escala azul (*Blue Channel*);
- Escala vermelha (*Red Channel*);
- Escala verde (*Green Channel*).

Cada versão é exibida em uma janela independente utilizando a função `cv2.imshow()`.

### Exercício 2 – Exibição em uma única janela

O segundo exercício apresenta o mesmo processamento de imagem, mas utiliza a biblioteca Matplotlib para organizar os quatro resultados em uma única janela.

As imagens são organizadas em uma grade 2x2 utilizando a função `plt.subplot()`.

A disposição permite comparar simultaneamente as diferentes representações da imagem original.

## Bibliotecas utilizadas

- **OpenCV (cv2):** leitura e processamento de imagens.
- **NumPy:** manipulação de matrizes e arrays multidimensionais.
- **Matplotlib:** visualização e organização de imagens em gráficos.

## Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/Jjonasfernandes/Projetos-de-Vis-o-Computacional.git
```

### 2. Acesse a pasta do projeto

```bash
cd projeto3
```

### 3. Instale as dependências

Acesse a pasta do exercício desejado e instale suas dependências:

**Exercício 1:**

```bash
pip install -r requirements.txt
cd ex1
```

**Exercício 2:**

```bash
pip install -r requirements.txt
cd ../ex2
```

### 4. Execute o código

Dentro da pasta do exercício escolhido, execute:

```bash
python main.py
```

## Objetivos de aprendizagem

- Compreender a representação digital de imagens.
- Conhecer os canais de cores RGB e BGR.
- Realizar a separação e manipulação de canais de cores.
- Converter imagens coloridas para escala de cinza.
- Utilizar OpenCV e Matplotlib para visualização de imagens.
- Compreender diferentes formas de exibição de resultados em Python.

No mais, busque nas bibliotecas oficiais!