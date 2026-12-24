# Crie um programa que vai ler vários números e colocar em uma lista.
# Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores
# ímpares digitados, respectivamente. Ao final, mostre o conteúdo das três listas geradas.
numeros = []
while True:
    numeros.append(int(input('Digite um valor: ')))
    cont = ' '
    while cont not in 'SN':
        cont = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
    if cont == 'N':
        break
pares = []
impares = []
for valor in range(len(numeros)):
    if numeros[valor] % 2 == 0:
        pares.append(numeros[valor])
    else:
        impares.append(numeros[valor])
print(f'Os valores digitados foram {numeros}')
print(f'Lista de valores PARES {pares}')
print(f'Lista de valores ÍMPARES {impares}')
