# Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando os espaços.
# ex: 
'''
    Apos a sopa
    A sacada da casa
    A torre da derrota
    O lobo ama bolo
    Anotaram a data da maratona
'''
frase = str((input('Digite uma frase: ')).upper().replace(' ', ''))
inversoFrase = ''
for letra in range(len(frase), 0, -1):
    inversoFrase += frase[letra-1]
print('O inverso de {} é {}'.format(frase, inversoFrase))
if frase == inversoFrase:
    print('Temos um palíndromo')
else:
    print('A frase digitada não é um palíndromo!')
# Outra maneira sem usar o for
frase = str((input('Digite uma frase: ')).strip().upper())
frase = frase.split()
frase = ''.join(frase)
inverso = frase[::-1]
print('O inverso de {} é {}'.format(frase, inverso))
if frase == inverso:
    print('Temos um palíndromo')
else:
    print('A frase digitada não é um palíndromo!')
