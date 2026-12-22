# Escreva um programa que leia um número N inteiro qualquer e mostre na tela os N primeiros elementos de
# uma Sequência de Fibonacci.
# Ex: 0 - 1 - 1 - 2 - 3 - 5 - 8
qtdNumFibo = int(input('Quantos termo vc quer mostrar? '))
primeiroFib = 0
segundoFib = 1
terceiroFib = 1
while qtdNumFibo > 0:
    print('{} - '.format(primeiroFib), end='')
    primeiroFib = segundoFib
    segundoFib = terceiroFib
    terceiroFib = primeiroFib + segundoFib
    qtdNumFibo -= 1
print('Fim')

