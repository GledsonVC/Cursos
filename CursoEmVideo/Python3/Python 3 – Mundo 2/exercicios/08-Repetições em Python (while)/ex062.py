# Melhore o DESAFIO 061, perguntando para o usuário se ele quer mostrar mais alguns termos.
# O programa encerrará quando ele disser que quer mostrar 0 termos.
# OBS:exercício 061
# Refaça o DESAFIO 051, lendo o primeiro termo e a razão de uma PA, mostrando os 10 primeiros termos da
# progressão usando a estrutura while.
# OBS exercício 051:
# Desenvolva um programa que leia o primeiro termo e a razão de uma PA. No final,
# mostre os 10 primeiros termos dessa progressão.
primeiroTermo = int(input('Primeiro termo: '))
razao = int(input('Razão: '))
cont = 10
termos = 10
mais = 1
while mais != 0:
    while (cont > 0 ):
        print(primeiroTermo, '->', end=' ')
        primeiroTermo += razao
        cont -= 1
    print('Pausa')
    mais = int(input('Quantos termos você quer mostrar mais? '))
    cont = mais
    termos += mais
print('Progressão finalizada com {} termos mostrado'.format(termos))
