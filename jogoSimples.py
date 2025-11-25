tabuleiro = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

def mostrar_tabuleiro(tabuleiro):
    for linha in tabuleiro:
        print(" | ".join(linha))
        print("-" * 9)

mostrar_tabuleiro(tabuleiro)

jogador_atual = 'X'

if jogador_atual == 'X':
    jogador_atual = 'O'
else:
    jogador_atual = 'X'

linha = int(input('Escolha a linha (0, 1 ou 2):  '))
coluna = int(input('Escolha a coluna (0, 1 ou 2):  '))

mostrar_tabuleiro(tabuleiro)

def verificar_vitoria(tabuleiro, jogador):
    # Linhas
    for linha in tabuleiro:
        if linha.count(jogador) == 3:
            return True
    # Colunas
    for c in range(3):
        if all(tabuleiro[l][c] == jogador for l in range(3)):
            return True
    # Diagonais
    if all(tabuleiro[i][i] == jogador for i in range(3)):
        return True
    if all(tabuleiro[i][2 - i] == jogador for i in range(3)):
        return True
    return False

def verificar_empate(tabuleiro):
    for linha in tabuleiro:
        if " " in linha:
            return False
    return True

tabuleiro = [[' ' for _ in range(3)] for _ in range(3)]
jogador_atual = 'X'

while True:
    mostrar_tabuleiro(tabuleiro)
    linha = int(input(f'Jogador {jogador_atual}, escolha a linha (0, 1 ou 2): '))
    coluna = int(input(f'Jogador {jogador_atual}, escolha a coluna (0, 1 ou 2): '))

    if tabuleiro[linha][coluna] != ' ':
        print("Posição já ocupada! Tente novamente.")
        continue

    tabuleiro[linha][coluna] = jogador_atual

    if verificar_vitoria(tabuleiro, jogador_atual):
        mostrar_tabuleiro(tabuleiro)
        print(f'Jogador {jogador_atual} venceu!')
        break

    if verificar_empate(tabuleiro):
        mostrar_tabuleiro(tabuleiro)
        print('Empate!')
        break

    jogador_atual = 'O' if jogador_atual == 'X' else 'X'
    tabuleiro[linha][coluna] = jogador_atual

