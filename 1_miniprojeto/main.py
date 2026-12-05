import keyboard
import numpy as np

# Criar o nosso mapa 5x5
mapa = np.random.randint(1, 10, size=(5, 5))

# Esconder o tesouro no nosso mapa
while True:
  tesouro_linha, tesouro_coluna = np.random.randint(0, 5, size=2)
  if (tesouro_linha, tesouro_coluna) != (0, 0):
    break

# Definir posição inicial e pontuação
posicao_jogador = (0, 0)
pontuacao = 0

# Loop Principal do jogo
while True:
  mapa_com_jogador = np.copy(mapa)
  mapa_com_jogador[posicao_jogador] = 0
  print("\n", mapa_com_jogador)
  print("Use as setas do teclado para mover (↑ | ↓ | ← | →) ou ESC para sair:")

  # Aguarda o pressionamento de uma tecla
  while True:
    evento = keyboard.read_event(suppress=True)
    if evento.event_type == keyboard.KEY_DOWN:
      tecla = evento.name
      break

  if tecla == "esc":
    print("Jogo encerrado.")
    break

  # Define a nova posição de acordo com a seta pressionada
  if tecla == "up":
    nova_posicao = (posicao_jogador[0] - 1, posicao_jogador[1])
  elif tecla == "down":
    nova_posicao = (posicao_jogador[0] + 1, posicao_jogador[1])
  elif tecla == "left":
    nova_posicao = (posicao_jogador[0], posicao_jogador[1] - 1)
  elif tecla == "right":
    nova_posicao = (posicao_jogador[0], posicao_jogador[1] + 1)
  else:
    continue  # Ignora qualquer outra tecla que não seja seta

  # Verifica limites do mapa
  if (
      nova_posicao[0] < 0
      or nova_posicao[0] >= mapa.shape[0]
      or nova_posicao[1] < 0
      or nova_posicao[1] >= mapa.shape[1]
  ):
    print("Posição inválida!")
    continue

  # Atualizar a posição real
  posicao_jogador = nova_posicao
  pontuacao += 1

  # Verificar se o jogador encontrou o tesouro
  if posicao_jogador == (tesouro_linha, tesouro_coluna):
    # Converte o mapa para texto (str) para poder inserir o "*"
    mapa_final = mapa.astype(str)
    mapa_final[tesouro_linha, tesouro_coluna] = "*"

    print("\n ===== Parabéns, você encontrou o tesouro! ======")
    print(mapa_final)
    print(f"PONTUAÇÃO FINAL: {pontuacao}")
    print(f"O tesouro estava em {(tesouro_linha, tesouro_coluna)}")
    break
