'''
Exercício Python 110: Adicione o módulo moeda.py criado nos desafios anteriores, uma função chamada resumo(), que mostre na tela algumas informações geradas pelas funções que já temos no módulo criado até aqui.
'''
import moeda


valor = float(input('Digite um preço: R$'))
acrescimo = int(input('Digite valor para o acrescimo: '))
reducao = int(input('Digite um valor para redução: '))
moeda.resumo(valor, acrescimo, reducao)
