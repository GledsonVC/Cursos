# Crie um programa que tenha uma função chamada voto() que vai receber como parâmetro o ano de nascimento
# de uma pessoa, retornando um valor literal indicando se uma pessoa tem voto NEGADO,
# OPCIONAL e OBRIGATÓRIO nas eleições.


def voto(nasc):
    from datetime import datetime
    print('-'*20)
    idade = datetime.today().year - nasc
    if idade < 16:
        return f'Com {idade} anos: NÃO VOTA.'
    elif (16 <= idade < 18) or (idade > 65):
        return f'Com {idade} anos: VOTO OPCIONAL.'
    else:
        return f'Com {idade} anos: VOTO OBRIGATÓRIO.'


anoN = int(input('Em que ano você nasceu? '))
print(voto(anoN))


## feito novamente para treino
def voto(ano):
    """Função que analisa a idade do eleitor e verifica se é obrigatório, opcional ou obrigatório ao voto.

    Args:
        idade (int): Ano de Nascimento.

    Returns:
        str: Imprime na tela se com a idade da pessoa é 'NEGADO', 'OPCIONAL', 'OBRIGATÓRIO'
    """
    from datetime import date


    idade = date.today().year - ano
    if idade < 16:
        print(f'Com {idade} anos o voto é NEGADO')
    elif 16 <= idade >= 70:
        print(f'Com {idade} anos o voto é OPCIONAL')
    else:
         print(f'Com {idade} anos o voto é OBRIGATÓRIO')


ano_nascimento = int(input('Em que ano você nasceu: '))
voto(ano_nascimento)