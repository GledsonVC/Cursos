# Faça um programa que tenha uma função chamada ficha(), que receba dois parâmetros opcionais:
# o nome de um jogador e quantos gols ele marcou. O programa deverá ser capaz de mostrar a ficha do
# jogador, mesmo que algum dado não tenha sido informado corretamente.
def ficha(n , g):
    if n.strip() == '':
        n = '<desconhecido>'
    if g.isnumeric():
        g = int(g)
    else:
        g = 0
    print(f'O jogador {n} fez {g} gol(s) no campeonato')


nome = str(input('Nome do jogador: '))
gol = str(input(f'Número de Gols: '))
ficha(nome, gol)


## feito novamente para treinar
def ficha(nome, gols):
    if nome.strip() == '':
        nome = 'Desconhecido'
    if gols.isnumeric():
        gols = int(gols)
    else:
        gols = 0
    return f'O jogador {nome.strip().title()} marcou {gols} gols.'

nome = str(input('Nome do jogador: '))
gols = str(input(f'Quantos gols? '))
print(ficha(nome, gols))
