# Melhore o jogo do DESAFIO 028 onde o computador vai "pensar" em um número entre 0 e 10.
# Só que agora o jogador vai tentar adivinhar até acertar, mostrando no final quantos palpites foram
# necessários para vencer.
# OBS desafio 28:
# Escreva um programa que faça o computador "pensar" em um número inteiro entre 0 e 5
# e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador.
# O programa deverá escrever na tela se o usuário venceu ou perdeu.
from random import randint
from time import sleep
computador = randint(0, 10)  # Faz o computador pensar entre 0 e 5
print(58 * '\033[32m=' + '\n||\033[31mVou pensar em um número entre 0 e 10. Tente advinhar...\033[32m||\n' + 58 * '=')
jogador = int(input('\033[33mEm que número eu pensei?\033[m '))  # Jogador tenta adivinhar
palpite = int(1)
print('\033[7mProcessando...\033[m')
sleep(3)
while jogador != computador:
    if jogador > computador:
        print('MENOS... Tente mais uma vez.')
    if jogador < computador:
        print('MAIS... Tente mais uma vez.')
    jogador = int(input('\033[33mTente novamente?\033[m '))  # Jogador tenta adivinhar
    palpite += 1
    print('\033[7mProcessando...\033[m')
    sleep(3)
print('\033[32mPARABÉNS! Você Acertou!, precisou de {} palpites\033[m'.format(palpite))

# professor fez com while false ou true
computador = randint(0, 10)
acertou = False
palpite = 0
while not acertou:
    jogador = int(input('Qual é o seu palpite? '))
    palpite += 1
    if jogador == computador:
        acertou = True
    else:
        if jogador < computador:
            print('Mais... Tente mais uma vez.')
        else:
            print('Menos... Tente mais uma vez.')
print('Acertou com {} tentativas. Parabéns'.format(palpite))
