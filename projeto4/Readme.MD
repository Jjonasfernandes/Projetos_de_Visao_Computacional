# Separação de Canais de Cores com OpenCV

## Objetivo

Este projeto demonstra como utilizar **OpenCV**, **NumPy** e **Matplotlib** para ler uma imagem, separar seus canais de cores (RGB) e visualizar individualmente a intensidade de cada canal.

## Resultado visual

A imagem abaixo ilustra a separação dos canais de cores
vermelho, verde e azul, apresentados individualmente
em escala de cinza.


![Separação dos canais RGB](image.png)
##### Você pode usar suas próprias imagens como exemplo

## Tecnologias utilizadas

- Python
- OpenCV
- NumPy
- Matplotlib

## Estrutura do projeto

```text
|projeto4/
|─── escaladecores/
|    ├── main.py
|    ├── praia.jpg
|    |── requirements.txt
|──── README.md
```

## Instalação das dependências

No terminal do VS Code, execute:

```bash
pip install -r requirements.txt
```

O arquivo `requirements.txt` deve conter:

```text
opencv-python
numpy
matplotlib
```

## Código

O programa realiza as seguintes operações:

1. Lê a imagem `praia.jpg` utilizando o OpenCV.
2. Verifica se a imagem foi carregada corretamente.
3. Separa os canais de cores azul, verde e vermelho.
4. Exibe cada canal individualmente em escala de cinza.
5. Organiza os resultados em uma única figura utilizando o Matplotlib.

## Conceitos estudados

### 1. Leitura de imagens

```python
img = cv2.imread("praia.jpg", cv2.IMREAD_COLOR)
```

O OpenCV carrega a imagem no formato BGR (Blue, Green, Red), que é sua ordem padrão de representação de cores.

### 2. Separação dos canais

```python
b, g, r = cv2.split(img)
```

A função `cv2.split()` divide a imagem em três matrizes, cada uma representando um canal de cor.

### 3. Visualização dos canais

```python
plt.imshow(r, cmap="gray")
```

O parâmetro `cmap="gray"` permite visualizar a intensidade de um canal individual em escala de cinza.

### 4. Organização dos gráficos

A função `plt.subplot()` organiza os três canais em uma única figura, facilitando a comparação entre eles.

## Como executar

No terminal, dentro da pasta do projeto, execute:

```bash
python main.py
```

## Resultado esperado

O programa apresenta três visualizações:

- **Red Channel:** intensidade do canal vermelho.
- **Green Channel:** intensidade do canal verde.
- **Blue Channel:** intensidade do canal azul.

Cada visualização representa a distribuição de intensidade de um canal de cor nos pixels da imagem original.

## Aprendizados

- Leitura e manipulação de imagens com OpenCV.
- Representação de imagens como matrizes NumPy.
- Compreensão dos canais de cores BGR e RGB.
- Separação e visualização individual de canais.
- Utilização do Matplotlib para visualização de imagens.