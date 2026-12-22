# Desenvolva um programa que leia seis números inteiros e mostre a soma apenas daqueles que forem pares.
# Se o valor digitado for ímpar, desconsidere-o.
soma = 0
qtdNumPar = 0
for c in range(1,7):
    n = int(input('Digite o {}º numero: '.format(c)))
    if n % 2 == 0:
        soma += n
        qtdNumPar += 1
print('Você informmou {} numeros pares e a soma foi {}'.format(qtdNumPar, soma))
