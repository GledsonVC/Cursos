# Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma lista.
# Caso o número já exista lá dentro, ele não será adicionado. No final, serão exibidos todos os valores
# únicos digitados, em ordem crescente.
numeros = list()
while True:
    numero = int(input('Digite um valor: '))
    if numero not in numeros: # verifica se o numero já existe antes de add
        numeros.append(numero)
        print('Valor adcionado com sucesso')
    else:
        print('Valor duplicado! Não vou adcionar ')
    continuar = ' '
    while continuar not in 'SN': # verifica se irá continuar no programa
        continuar = str(input('Deseja continuar? [S/N]: ')).strip().upper()[0]
    if continuar == 'N': # sai do loop se respondeu N
        break
numeros.sort() # organiza em ordem crescente
print(f'Você digitou os valores: {numeros}') # Mostra a lista dos números
