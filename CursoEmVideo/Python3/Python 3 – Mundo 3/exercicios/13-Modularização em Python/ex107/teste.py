'''
Exercício Python 107: Crie um módulo chamado moeda.py que tenha as funções incorporadas aumentar(), diminuir(), dobro() e metade(). Faça também um programa que importe esse módulo e use algumas dessas funções.
'''
import moeda


valor = float(input('Digite um preço: R$'))
print(f'Aumento de 10% do valor R${valor}, fica R${moeda.aumentar(valor)}')
print(f'Diminuição de 10% do valor R${valor}, fica R${moeda.diminuir(valor)}')
desejo = ' '
taxa = 10
while desejo not in 'SN':
    desejo = str(input(f'Deseja calcular uma taxa diferente de {taxa}% [S/N]? ')).strip().upper()[0]
    if desejo == 'S':
        taxa = int(input('Qual a porcentagem da taxa: '))
        print(f'Aumento de {taxa}% do valor R${valor}, fica R${moeda.aumentar(valor, taxa)}')
        print(f'Diminuição de {taxa}% do valor R${valor}, fica R${moeda.diminuir(valor, taxa)}')
        desejo = ' '
    elif desejo == 'N':
        break
print(f'O dobro de R${valor} é R${moeda.dobro(valor)}')
print(f'A metade de R${valor} é R${moeda.metade(valor)}')
