# Faça um programa que leia um número inteiro e diga se ele é ou não um número primo.
numero = int(input('Digite um número: '))
qteDiv = 0
for c in range(1,numero+1):
    if numero % c == 0:
        qteDiv += 1
if(qteDiv == 2):
    print('O número {} É PRIMO!'.format(numero))
else:
    print('O numero {} NÃO É PRIMO!'.format(numero))
