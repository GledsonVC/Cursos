# Refaça o DESAFIO 035 dos triângulos, acrescentando o recurso de mostrar que tipo de triângulo
# será formado:
# - EQUILÁTERO: todos os lados iguais
# - ISÓSCELES: dois lados iguais, um diferente
# - ESCALENO: todos os lados diferentes
'''
OBS: Relembrando o desafio 35.
Desenvolva um programa que leia o comprimento de três retas e diga ao usuário
se elas podem ou não formar um triângulo.
'''
cores = {
    'limpa': '\033[m',
    'amarelo': '\033[33m',
    'azul': '\033[34m',
    'verde': '\033[32m',
    'vermelho': '\033[31m',
}
print(28*'{}='.format(cores['amarelo']) +'\n||Analisador de Triângulos||\n'+28*'=')
a = float(input('{}Primeira reta: {}'.format(cores['azul'], cores['limpa'])))
b = float(input('{}Segunda reta: {}'.format(cores['azul'], cores['limpa'])))
c = float(input('{}Terceira reta: {}'.format(cores['azul'], cores['limpa'])))
if (a+b>c) and (b+c>a) and (a+c>b):
    print('{}Os seguimentos acima {}PODEM FORMAR{} triângulo{}'.format(cores['amarelo'], cores['verde'], cores['amarelo'], cores['limpa']),end=' ')
    if a == b == c:
        print('{}EQUILÁTERO{}'.format(cores['verde'], cores['limpa']))
    elif a != b != c != a:
        print('{}ESCALENO{}'.format(cores['verde'], cores['limpa']))
    else:
        print('{}ISÓSCELES{}'.format(cores['verde'], cores['limpa']))
else:
    print('{}Os seguimentos acima {}NÃO PODEM FORMAR{} triângulo{}'.format(cores['amarelo'], cores['vermelho'], cores['amarelo'], cores['limpa']))
