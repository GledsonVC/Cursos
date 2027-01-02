'''
Exercício Python 111: Crie um pacote chamado utilidadesCeV que tenha dois módulos internos chamados moeda e dado. Transfira todas as funções utilizadas nos desafios 107, 108 e 109 para o primeiro pacote e mantenha tudo funcionando.
'''
from utilidadesCeV import moeda

valor = float(input('Digite um preço: R$'))
acrescimo = int(input('Digite valor para o acrescimo: '))
reducao = int(input('Digite um valor para redução: '))
moeda.resumo(valor, acrescimo, reducao)
