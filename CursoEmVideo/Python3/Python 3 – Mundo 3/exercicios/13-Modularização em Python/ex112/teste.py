'''
Exercício Python 112: Dentro do pacote utilidadesCeV que criamos no desafio 111, temos um módulo chamado dado. Crie uma função chamada leiaDinheiro() que seja capaz de funcionar como a função imputa(), mas com uma validação de dados para aceitar apenas valores que seja monetários.
'''
from utilidadesCeV import moeda, dado


valor = dado.leiaDinheiro('Digite um preço: R$')
acrescimo = dado.leiaInt('Digite valor para o acrescimo: ')
reducao = dado.leiaInt('Digite um valor para redução: ')
moeda.resumo(valor, acrescimo, reducao)
