'''
Exercício Python 108: Adapte o código do desafio #107, criando uma função adicional chamada moeda() que consiga mostrar os números como um valor monetário formatado.
'''
import moeda


valor = float(input('Digite um preço: R$'))
taxa = 10
print(f'Aumento de {taxa}% do valor {moeda.moeda(valor)}, fica {moeda.moeda(moeda.aumentar(valor))}')
print(f'Diminuição de {taxa}% do valor {moeda.moeda(valor)}, fica {moeda.moeda(moeda.diminuir(valor))}')
desejo = ' '
while desejo not in 'SN':
    desejo = str(input(f'Deseja calcular uma taxa diferente de {taxa}% [S/N]? ')).strip().upper()[0]
    if desejo == 'S':
        taxa = int(input('Qual a porcentagem da taxa: '))
        print(f'Aumento de {taxa}% do valor {moeda.moeda(valor)}, fica {moeda.moeda(moeda.aumentar(valor, taxa))}')
        print(f'Diminuição de {taxa}% do valor {moeda.moeda(valor)}, fica {moeda.moeda(moeda.diminuir(valor, taxa))}')
        desejo = ' '
    elif desejo == 'N':
        break
print(f'O dobro de {moeda.moeda(valor)} é {moeda.moeda(moeda.dobro(valor))}')
print(f'A metade de {moeda.moeda(valor)} é {moeda.moeda(moeda.metade(valor))}')
