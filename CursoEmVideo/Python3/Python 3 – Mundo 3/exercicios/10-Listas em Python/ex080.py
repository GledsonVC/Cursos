# Crie um programa onde o usuário possa digitar cinco valores numéricos e cadastre-os em uma lista, já
# na posição correta de inserção (sem usar o sort()). No final, mostre a lista ordenada na tela.
lista = []
for c in range(5): # iniciando loop para cadastro de 5 numeros
    numero = int(input('Digite um valor: '))
    if c == 0 or numero > lista[-1]: # se for primeiro numero ou maior que o final da lista ele add
        lista.append(numero) #adciona no final da lista
        print('Valor adicionado no final da lista')
    else:
        for posicao in range(0,len(lista)): # loop para verificação na posição que irá colocar de 0 a 5
            if numero <= lista[posicao]: # se numero digitado menor que da lista na posição 
                lista.insert(posicao, numero) # Adciona na posição o número
                print(f'Valor adcionado na posição {posicao}')
                break
print(f'Os valores digitados em ordem foram {lista}')
'''
        # professor fez assim
        pos = 0
        while pos < len(lista):
            if num <= lista[pos]:
                lista.insert(pos, num)
                print(f'Adcionado na posição {pos} da lista')
                break
            pos += 1
'''