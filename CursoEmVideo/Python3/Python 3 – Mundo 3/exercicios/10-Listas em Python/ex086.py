# Crie um programa que declare uma matriz de dimensão 3x3 e preencha com valores lidos pelo teclado.
# No final, mostre a matriz na tela, com a formatação correta.
matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for l in range(0, 3):
    for c in range(0, 3):
        matriz[l][c] = int(input(f'Digite um valor para [{l}, {c}]: '))
print('-='*30)
for l in range(0, 3):
    for c in range(0, 3):
        print(f'[{matriz[l][c]: ^3}]', end='')
    print()

## treinando a logica novamente
matriz3X3 = list()
for linha in range(3):
    matriz_linha = []
    for coluna in range(3):
        valor = int(input(f'Digite o valor para matriz na posição {linha+1}x{coluna+1}: '))
        matriz_linha.append(valor)
    matriz3X3.append(matriz_linha)
for linha in range(len(matriz3X3)):
    for coluna in range(len(matriz3X3[linha])):
        print(f'[{matriz3X3[linha][coluna]:^3}]', end='')
    print()