# Crie um programa que leia dois números e mostre a soma entre eles.
nun1 = int(input('\033[1;31mDigite um valor: \033[m'))
num2 = int(input('\033[1;31mDigite outro valor: \033[m'))
s = nun1 + num2
print('\033[1;33mA soma de \033[0;34m{0} \033[1;33mmais \033[0;34m{1} \033[1;33mé igual \033[1;32m{2}\033[m'.format(nun1, num2, s))
