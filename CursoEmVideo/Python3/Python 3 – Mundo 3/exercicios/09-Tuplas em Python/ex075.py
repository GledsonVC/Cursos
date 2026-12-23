# Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. No final, mostre:
# A) Quantas vezes apareceu o valor 9.
# B) Em que posição foi digitado o primeiro valor 3.
# C) Quais foram os números pares.
numeros = (
    int(input('Digite o primeiro número: ')),
    int(input('Digite o segundo número:: ')),
    int(input('Digite o terceiro número: ')),
    int(input('Digite o quarto número: ')))
# Mostrando tupla
print(f'Você digitou os valores {numeros}')
# A: quantas vezes apareceu o valor 9
print(f'O valor 9 apareceu {numeros.count(9)} vezes')
# B: Em que posição foi digitado o primeiro valor 3.
if 3 in numeros:
    print(f'O valor 3 foi digitado na {numeros.index(3) + 1}ª posição')
else:
    print('O valor 3 não foi digitado em nenhuma posição')
# C: Quais foram os números pares.
print('O valores pares digitados foram ', end='')
for numero in numeros:
    if numero % 2 == 0:
        print(numero, end=' ')
