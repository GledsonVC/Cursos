# Escreva um programa que faça o computador "pensar" em um número inteiro entre 0 e 5
# e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador.
# O programa deverá escrever na tela se o usuário venceu ou perdeu.
from random import randint
from time import sleep
computador = randint(0, 5)  # Faz o computador pensar entre 0 e 5
print(58 * '\033[32m=' + '\n||\033[31mVou pensar em um número entre 0 e 5. Tente advinhar...\033[32m||\n' + 58 * '=')
jogador = int(input('\033[33mEm que número eu pensei?\033[m '))  # Jogador tenta adivinhar
print('\033[7mProcessando...\033[m')
sleep(3)
if computador == jogador:
    print('\033[32mPARABÉNS! Você advinhou!, Pensei exatamente em {}\033[m'.format(jogador))
else:
    print('\033[31mPERDEU! Eu pensei no número {} e não no {}! Perdeu!\033[m'.format(computador, jogador))
