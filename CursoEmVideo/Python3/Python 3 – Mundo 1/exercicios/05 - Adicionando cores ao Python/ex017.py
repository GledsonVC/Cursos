# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo, calcule e mostre o comprimento da hipotenusa.
from math import hypot
co = float(input('\033[33mDigite o cateto oposto: \033[m'))
ca = float(input('\033[33mDigite o cateto adjacente: \033[m'))
print('A \033[4mhipotenusa\033[m de:\n' \
' \033[4mCateto Oposto\033[m = \033[31m{}\033[m \n' \
' \033[4mCateto Adjacente\033[m = \033[31m{}\033[m \n' \
'é igual a\n' \
' \033[4mHipotenusa\033[m = \033[32m{:.2f}\033[m'.format(co, ca, hypot(co, ca)))
