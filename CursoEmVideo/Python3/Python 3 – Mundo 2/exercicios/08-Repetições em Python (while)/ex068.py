# Faça um programa que jogue par ou ímpar com o computador. O jogo só será interrompido quando
# o jogador perder, mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.
from random import randint
print('-='*30)
print('VAMOS JOGAR PAR OU ÍMPAR')
print('-='*30)
vitoria = 0
resultado = ''
while True:
    computador = randint(1,2)
    jogador = int(input('Diga o valor: '))
    soma = computador + jogador
    while True:
        escolha = str(input('Par ou Ímpar: [P/I]')).strip().upper()[0]
        if escolha in 'PI':
            break
    print('-'*30)
    print(f'Você jogou {jogador} e a computador {computador}. Total de {soma} deu', end=' ')
    print('PAR.' if soma % 2 == 0 else 'ÍMPAR.') # escreve Par se for Par ou Impar
    print('-'*30)
    if soma % 2 == 0:
        resultado = 'P'
    else:
        resultado = 'I'
    if escolha == resultado:
        vitoria+=1
        print('\033[32mVocê VENCEU!\033[m')
    else:
        print('\033[31mVOCÊ PERDEU!\033[m')
        break
    print('Vamos jogar novamente...')
print('-='*30)
print(f'\033[31mGAME OVER!\033[m Você venceu \033[32m{vitoria}\033[m vezes.')

# Maneira do professor
print('\n\nMetodo do professor')
v = 0
while True:
    jogador = int(input('Diga um valor: '))
    computador = randint(0, 10)
    total = jogador + computador
    tipo = ' '
    while tipo not in 'PI':
        tipo = str(input('Par ou Ímpar? [P/I] ')).strip().upper()[0]
    print(f'Você jogou {jogador} e o computador {computador}. Total de {total} ', end='')
    print('DEU PAR' if total % 2 == 0 else 'DEU ÍMPAR')
    if tipo == 'P':
        if total % 2 == 0:
            print('VOCÊ VENCEU!')
            v += 1
        else:
            print('VOCÊ PERDEU!')
            break
    elif tipo == 'I':
        if total % 2 == 1:
            print('VOCÊ VENCEU!')
            v += 1
        else:
            print('VOCÊ PERDEU!')
            break
    print('Vamos jogar novamente...')
print(f'GAME OVER! Você venceu {v} vezes.')
