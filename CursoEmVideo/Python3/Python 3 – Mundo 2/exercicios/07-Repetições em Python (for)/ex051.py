# Desenvolva um programa que leia o primeiro termo e a razão de uma PA. No final,
# mostre os 10 primeiros termos dessa progressão.
primeiroTermo = int(input('Primeiro termo: '))
razao = int(input('Razão: '))
for cont in range(0, 10):
    print(primeiroTermo, '->', end=' ')
    primeiroTermo += razao
print('Fim...')

# professor fez
primeiro = int(input('Primeiro termo: '))
razao = int(input('Razão: '))
decimo = primeiro + ((10-1) * razao)
for c in range(primeiro, decimo+razao, razao):
    print('{} '.format(c), end='-> ')
print('ACABOU')