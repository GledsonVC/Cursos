# Aprimore o desafio anterior, mostrando no final:
# A) A soma de todos os valores pares digitados.
# B) A soma dos valores da terceira coluna.
# C) O maior valor da segunda linha.
matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
somaPares = somaTerceiraColuna = 0
maiorSegundaLinha = int()
for l in range(0, 3):
    for c in range(0, 3):
        matriz[l][c] = int(input(f'Digite um valor para [{l}, {c}]: '))
        if matriz[l][c] % 2 == 0:
            somaPares += matriz[l][c]
        if c == 2:
            somaTerceiraColuna += matriz[l][c]
print('-='*30)
for l in range(3):
    for c in range(3):
        print(f'[{matriz[l][c]: ^3}]', end='')
    print()
print('=-'*30)
print(f'A soma dos valores pares é {somaPares}.')
print(f'A soma dos valores da terceira coluna é {somaTerceiraColuna}.')
for c in range(0, 3):
    if (c == 0) or (matriz[1][c] > maiorSegundaLinha):
        maiorSegundaLinha = matriz[1][c]
print(f'A maior valor da segunda linha é {maiorSegundaLinha}')

## treinando a logica novamente
matriz3X3 = list()
soma_valores_pares = soma_terceira_coluna = 0
maior_valor_segunda_linha =  int()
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
print('='*30)
for linha in range(len(matriz3X3)):
    for coluna in range(len(matriz3X3[linha])):
        if matriz3X3[linha][coluna] % 2 == 0: # if para somar todos valores
            soma_valores_pares += matriz3X3[linha][coluna]
        if coluna == 2: # if para somar a terceira coluna
            soma_terceira_coluna += matriz3X3[linha][coluna]
        if linha == 1: ## se linha0 e coluna 0 já atribui valor se não compara
            if coluna == 0 or maior_valor_segunda_linha < matriz3X3[linha][coluna]:
                maior_valor_segunda_linha = matriz3X3[linha][coluna]


print(soma_valores_pares)
print(soma_terceira_coluna)
print(maior_valor_segunda_linha)