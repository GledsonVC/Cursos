# Faça um programa que tenha uma lista chamada números e duas funções chamadas sorteia() e somaPar().
# A primeira função vai sortear 5 números e vai colocá-los dentro da lista e a segunda função vai mostrar
# a soma entre todos os valores pares sorteados pela função anterior.
from random import randint
from time import sleep


def sorteia(lista):
    print('Sorteando 5 valores da lista: ', end='')
    for i in range(0, 5):
        sleep(0.5)
        num = randint(0, 10)
        print(num, end=' ', flush=True)
        lista.append(num)
    print('PRONTO!')


def somaPar(lista):
    soma = 0
    for valor in lista:
        if valor % 2 == 0:
            soma += valor
    print(f'Somando os valores pares de {lista[:]}, temos {soma}')


numeros = list()
sorteia(numeros)
somaPar(numeros)


## treinando novamente fiz assim
def sorteia(numeros):
    while True:
        numero = randint(0,9)
        if numero not in numeros and numero%2 == 1:
            numeros.append(numero)
        if len(numeros) == 5:
            break 

def somaPar(numeros):
    soma = int()
    for numero in numeros:
        if numero % 2 == 0:
            soma += numero
    print(f'A soma entre os números {numeros} é {soma}')