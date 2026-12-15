# Desenvolva um programa que leia as duas notas de um aluno, calcule e mostre a sua média.
n1 = float(input('\033[1;31mDigite a primeira nota: \033[m'))
n2 = float(input('\033[1;31mDigite a segunda nota: \033[m'))
print('\033[1;31mA media entre \033[1;34m{:.1f} \033[1;31me \033[1;34m{:.1f} \033[1;31mé igual a: \033[1;32m{:.1f}'.format(n1, n2, (n1+n2)/2))
