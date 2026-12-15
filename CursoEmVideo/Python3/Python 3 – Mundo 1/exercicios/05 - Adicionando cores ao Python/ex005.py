# Faça um programa que leia um número inteiro e mostre na tela o seu sucessor e seu antecessor.
n = int(input('\033[1;31mDigite um número inteiro: \033[m'))
print('\033[1;31mO número: \033[1;34m{} \n\033[1;31mSeu numero sucessor é \033[1;32m{} \033[1;31me número antecessor é \033[1;32m{}\033[m'.format(n, (n+1), (n-1)))
