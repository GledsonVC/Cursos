# Faça um programa que leia três números e mostre qual é o maior e qual é o menor.
numero1 = int(input('Primeiro valor: '))
numero2 = int(input('Segundo valor: '))
numero3 = int(input('Terceiro valor: '))
# Verifica quem é o número menor
if numero1 < numero2:
    numeroMenor = numero1
else:
    numeroMenor = numero2
if numero3 < numeroMenor:
    numeroMenor = numero3
# Verifica quem é o número maior
if numero1 > numero2:
    numeroMaior = numero1
else:
    numeroMaior = numero2
if numero3 > numeroMaior:
    numeroMaior = numero3
print('O menor valor digitado foi {}'.format(numeroMenor))
print('O maior valor digitado foi {}'.format(numeroMaior))
