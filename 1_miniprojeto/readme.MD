# 🏴‍☠️ Caça ao Tesouro com NumPy

Um jogo de lógica e exploração desenvolvido em **Python** utilizando matrizes **NumPy**. O objetivo é navegar por um mapa bidimensional e encontrar o tesouro escondido utilizando o menor número de movimentos possível.

---

## 🎯 Objetivo do Jogo

O mapa é representado por uma **matriz NumPy bidimensional**, onde cada célula corresponde a uma coordenada/posição. Um número aleatório é escondido em uma das células representando o tesouro, e o jogador deve explorá-lo até encontrá-lo.

---

## 📜 Regras

* **Ponto de Partida:** O jogador sempre inicia na posição `(0, 0)` do mapa.
* **Movimentação:** É permitido mover-se apenas uma casa por vez em quatro direções cardeais:
  * ⬆️ **Cima**
  * ⬇️ **Baixo**
  * ⬅️ **Esquerda**
  * ➡️ **Direita**
  * *(Não é permitido pular células ou mover-se na diagonal).*
* **Condição de Vitória:** O jogo termina assim que o jogador alcançar a célula onde o tesouro está escondido.
* **Pontuação:** A pontuação final é calculada com base na eficiência do jogador — quanto menos movimentos forem necessários para achar o tesouro, maior será a pontuação.

---

## 🚀 Desafio Extra (Recomendações)

Para aprofundar os estudos em manipulação de arrays e exercitar o raciocínio lógico:
* **Expanda para múltiplas dimensões:** Implemente um sistema de **"andares"** utilizando matrizes tridimensionais (`3D`) ou de dimensões superiores (`N-D`), adicionando comandos para *subir* e *descer* entre os níveis do mapa.

---

## 🛠️ Tecnologias

* **Python 3.x**
* **NumPy** (`pip install numpy`)

---

## ▶️ Como Executar

1. Certifique-se de ter o NumPy instalado:
   ```bash
   pip install numpy
   ```
2. Execute o script principal do jogo:
   ```bash
   python caca_ao_tesouro.py
   ```
