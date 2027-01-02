'''
Exercício Python 109: Modifique as funções que foram criadas no desafio 107 para que elas aceitem um parâmetro a mais, informando se o valor retornado por elas vai ser ou não formatado pela função moeda(), desenvolvida no desafio 108.
'''

import moeda


valor = float(input('Digite um preço: R$'))
taxa = 10
print(f'Aumento de {taxa}% do valor {moeda.moeda(valor)}, fica {moeda.aumentar(valor, taxa, True)}')
print(f'Diminuição de {taxa}% do valor {moeda.moeda(valor)}, fica {moeda.diminuir(valor, taxa, True)}')
desejo = ' '
while desejo not in 'SN':
    desejo = str(input(f'Deseja calcular uma taxa diferente de {taxa}% [S/N]? ')).strip().upper()[0]
    if desejo == 'S':
        taxa = int(input('Qual a porcentagem da taxa: '))
        print(f'Aumento de {taxa}% do valor {moeda.moeda(valor)}, fica {moeda.aumentar(valor, taxa, True)}')
        print(f'Diminuição de {taxa}% do valor {moeda.moeda(valor)}, fica {moeda.diminuir(valor, taxa, True)}')
        desejo = ' '
    elif desejo == 'N':
        break
print(f'O dobro de {moeda.moeda(valor)} é {moeda.dobro(valor, True)}')
print(f'A metade de {moeda.moeda(valor)} é {moeda.metade(valor, True)}')
