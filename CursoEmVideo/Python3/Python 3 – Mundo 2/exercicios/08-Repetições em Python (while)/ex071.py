# Crie um programa que simule o funcionamento de um caixa eletrônico.
# No início, pergunte ao usuário qual será o valor a ser sacado (número inteiro) e o programa vai
# informar quantas cédulas de cada valor serão entregues.
# OBS: considere que o caixa possui cédulas de R$50, R$20, R$10 e R$1.

cinquenta = vinte = dez = um = 0
saque = int(input('Qual o valor que será sacado? R$'))
while True:
    if saque >= 50:
        cinquenta += 1
        saque -= 50
    elif saque < 50 and cinquenta > 0:
        print(f'Total de {cinquenta} cedulas de R$50,00')
        break
    else:
        break
while True:
    if saque >= 20:
        vinte += 1
        saque -= 20
    elif saque < 20 and vinte > 0:
        print(f'Total de {vinte} cedulas de R$20,00')
        break
    else:
        break
while True:
    if saque >= 10:
        dez += 1
        saque -= 10
    elif saque < 10 and dez > 0:
        print(f'Total de {dez} cedulas de R$10,00')
        break
    else:
        break
while True:
    if saque >= 1:
        um += 1
        saque -= 1
    elif saque < 1 and um > 0:
        print(f'Total de {um} cedulas de R$1,00')
        break
    else:        
        break

# lógica do professor bem melhor
valor = int(input('Que valor você quer sacar? R$'))
cedula = 50
totalCedula = 0
while True:
    if valor >= cedula:
        valor -= cedula
        totalCedula += 1
    else:
        if totalCedula > 0:
            print(f'Total de {totalCedula} cedula de R${cedula}')
        if cedula == 50:
            cedula = 20
        elif cedula == 20:
            cedula = 10
        elif cedula == 10:
            cedula = 1
        totalCedula = 0
        if valor == 0:
            break
