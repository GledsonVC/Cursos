# Refaça o DESAFIO 051, lendo o primeiro termo e a razão de uma PA, mostrando os 10 primeiros termos da
# progressão usando a estrutura while.
# OBS exercício 051:
# Desenvolva um programa que leia o primeiro termo e a razão de uma PA. No final,
# mostre os 10 primeiros termos dessa progressão.
primeiroTermo = int(input('Primeiro termo: '))
razao = int(input('Razão: '))
cont = 1
while cont <=10:
    print(primeiroTermo, '->', end=' ')
    primeiroTermo += razao
    cont += 1
print('FIM')
