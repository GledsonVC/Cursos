# Faça um programa que mostre a tabuada de vários números, um de cada vez, para cada valor
# digitado pelo usuário.
# O programa será interrompido quando o número solicitado for negativo.
while True:
    numero = int(input('\nTabuada de qual valor? '))
    print('=' * 14)
    if numero < 0:
        break
    for cont in range(1, 11):
        print(f'{numero:>2} x {cont:>2} = {numero*cont:>2}')
    print('='*14)
print('FIM...')
