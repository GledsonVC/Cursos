# Faça um programa que leia o peso de cinco pessoas. No final, mostre qual foi o maior e o menor peso lidos.
menorPeso = 0
maiorPeso = 0
for pessoa in range(1, 6):
    peso = float(input('Digite o peso da {}ª pessoa (Kg): '.format(pessoa)))
    if pessoa == 1:
        menorPeso = peso
        maiorPeso = peso
    else:
        if peso < menorPeso:
            menorPeso = peso
        if peso > maiorPeso:
            maiorPeso = peso
print('O menor peso lido foi {}Kg'.format(menorPeso))
print('O maior peso lido foi {}Kg'.format(maiorPeso))
