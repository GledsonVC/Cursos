# Faça um programa que calcule a soma entre todos os números impares que são múltiplos de três e
# que se encontram no intervalo de 1 até 500.
multiplo = 0
somaMultiplo = 0
for contador in range(1, 501, 2):
    if contador%3 == 0:
        multiplo += 1
        somaMultiplo += contador
print('A soma de todos os {} valores solicitados é {}'.format(multiplo, somaMultiplo))
