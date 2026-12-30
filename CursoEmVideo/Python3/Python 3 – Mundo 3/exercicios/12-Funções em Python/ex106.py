# Faça um mini-sistema que utilize o Interactive Help do Python. O usuário vai digitar o comando e o
# manual vai aparecer. Quando o usuário digitar a palavra 'FIM', o programa se encerrará. Importante:
# use cores.
from time import sleep
cores = (
    '\033[m',          # 0 - sem cores
    '\033[0;30;42m',   # 1 - verde
    '\033[0;30;44m',   # 2 - azul
    '\033[0;30;41m',   # 3 - vermelho
    '\033[7;30m'       # 4 - branco
)


def ajuda(comando):
    titulo(f'Acessando o manual do comando \'{comando}\'', 2)
    print(cores[4], end='')
    help(comando)
    print(cores[0], end='')
    print()
    sleep(2)


def titulo(mensagem, cor=0):
    t = len(mensagem) + 2
    print(cores[cor], end='')
    print('~' * t)
    print(f' {mensagem} ')
    print('~' * t)
    print(cores[0], end='')
    sleep(1)


# Programa
while True:
    titulo('SISTEMA DE AJUDA PYTHON', 1)
    funcao = str(input('Função ou Biblioteca > '))
    if funcao.upper() == 'FIM':
        break
    else:
        ajuda(funcao)
titulo('ATÉ LOGO!', 3)
