# Faça um programa que leia nome e peso de várias pessoas, guardando tudo em uma lista. No final, mostre:
# A) Quantas pessoas foram cadastradas.
# B) Uma listagem com as pessoas mais pesadas.
# C) Uma listagem com as pessoas mais leves.
pessoas = list()
pesado = leve = 0
while True:
    cadastro = list()
    cadastro.append(str(input('Nome: ').strip().upper()))
    cadastro.append(float(input('Peso: ')))
    if len(pessoas) == 0:
        pesado = leve = cadastro[1]
    else:
        if cadastro[1] > pesado:
            pesado = cadastro[1]
        if cadastro[1] < leve:
            leve = cadastro[1]
    pessoas.append(cadastro[:])
    cont = ' '
    while cont not in 'SN':
        cont = str(input('Deseja continuar: [S/N]')).strip().upper()[0]
    if cont == 'N':
        break
    cadastro.clear()
print('-='*30)
print(f'Ao todo, você cadastrou {len(pessoas)} pessoas.')
print(f'O maior peso foi de {pesado:.2f}Kg. Peso de ', end='')
for c in pessoas:
    if c[1] == pesado:
        print(f'[{c[0]}] ', end='')
print()
print(f'O menor peso foi de {leve:.2f}Kg. Peso de:', end='')
for c in pessoas:
    if c[1] == leve:
        print(f'[{c[0]}] ', end='')
print()

## treinando a logica novamente
pessoas = list()
dados_pessoa = list()
while True:
    nome = str(input('Digite o nome: ')).strip().title()
    dados_pessoa.append(nome)
    peso = float(input(f'{nome.title()} tem quantos Kg? '))
    dados_pessoa.append(peso)
    pessoas.append(dados_pessoa[:])
    dados_pessoa.clear()
    while True:
        continua = str(input('Deseja continuar cadastrando pessoas [S/N]?: ')).strip().upper()[0]
        if continua not in ('SN'):
            print('Tente novamente!')
        else:
            break
    if continua == 'N':
        break
print(dados_pessoa)
print(pessoas)
print(len(pessoas)) #A

# pessoas = [['Gledson Cavalheiro', 95.0], ['Ellen Yonobi', 72.0], ['Luan Yonobi Cavalheiro', 45.0]]
pesado = leve = 0 # B,C
for pessoa in range(0, len(pessoas)):
    if pessoas[pessoa][1] >= 90:
        pesado += 1
    if pessoas[pessoa][1] < 70:
        leve += 1
print(f'Contem cadastrado {pesado} pessoa(s) pesadas')
print(f'Contem cadastrado {leve} pessoa(s) pesadas')
