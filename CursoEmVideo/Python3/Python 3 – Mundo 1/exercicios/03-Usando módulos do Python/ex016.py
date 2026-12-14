# Crie um programa que leia um número Real qualquer pelo teclado e mostre na tela a sua porção Inteira.
from math import trunc
numero = float(input('Digite um número Real: '))
print('O valor digitado foi {} e sua porção inteira é {}'.format(numero, trunc(numero)))
# print sem importar função alguma
print('o valor digitado foi {} e sua porção inteira é {}'.format(numero, int(numero)))
