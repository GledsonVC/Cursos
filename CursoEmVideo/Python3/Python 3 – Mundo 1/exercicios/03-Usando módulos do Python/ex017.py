# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo, calcule e mostre o comprimento da hipotenusa.
from math import hypot
co = float(input('Digite o cateto oposto: '))
ca = float(input('Digite o cateto adjacente: '))
print('A hipotenusa de:\n' \
' Cateto Oposto = {} \n' \
' Cateto Adjacente = {} \n' \
'é igual a\n' \
' Hipotenusa = {:.2f}'.format(co, ca, hypot(co, ca)))
