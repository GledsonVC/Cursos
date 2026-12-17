# Crie um programa que faça o computador jogar Jokenpô com você.
from random import randint
from time import sleep

emoji = ('\U0000270A', '\U0000270B', '\U0000270C\uFE0F', '\U0001F595')
print('''
Sua opções:
{}[ 0 ]PEDRA
{}[ 1 ]PAPEL
{} [ 2 ]TESOURA'''.format(emoji[0], emoji[1], emoji[2]))
opcoes = ('PEDRA', 'PAPEL', 'TESOURA', 'JOGADA INVÁLIDA') # opções possíveis no jogo
jogador = int(input('Qual a sua jogada? '))
if (str(jogador) in '012'):
    print(emoji[jogador])
else:
    print(emoji[3]) # jogada inválida
computador = int(randint(0, 2))
#Animação escrevendo JOKENPO com tempo
print('\n{}JO'.format(emoji[0]))
sleep(1)
print('{}KEM.'.format(emoji[1]))
sleep(1)
print('{} PO!!!\n'.format(emoji[2]))
# Amostra das jogas
print(5*'{}{}{} '.format(emoji[0], emoji[1], emoji[2]))
print('\U0001F916  Computador jogou:{} \033[31m{}\033[m'.format(emoji[computador], opcoes[computador]))
if (str(jogador) in '012'):
    print('\U0001F600 Jogador jogou:    {} \033[32m{}\033[m'.format(emoji[jogador], opcoes[jogador]))
else:
    print('\U0001F92C Jogador jogou:    {} \033[41m{}\033[m'.format(emoji[3], opcoes[3])) # JOGADA INVÁLIDA do jogador
print(5*'{}{}{} '.format(emoji[0], emoji[1], emoji[2]))
# LOGICA E PRINT NA TELA PARA VER QUEM GANHOU
if jogador == computador:
    print('\U0001F600\U0001F916 \033[7;37;40mEMPATE\033[m \U0001F916\U0001F600')
elif ((jogador == 0 and computador == 1) or 
      (jogador == 1 and computador == 2) or 
      (jogador == 2 and computador == 0)):
    print('\U0001F916 \033[31mCOMPUTADOR VENCE\033[m')
elif ((jogador == 0 and computador == 2) or 
      (jogador == 1 and computador == 0) or 
      (jogador == 2 and computador == 1)):
    print('\U0001F973 \033[32mJOGADOR VENCE\033[m')
else:
    print('\U0001F916 \033[31mCOMPUTADOR VENCE\033[m')
print()
