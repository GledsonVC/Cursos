#  Crie um programa que tenha uma função fatorial() que receba dois parâmetros: o primeiro que indique o
#  número a calcular e outro chamado show, que será um valor lógico (opcional) indicando se será mostrado
#  ou não na tela o processo de cálculo do fatorial.


def fatorial(n, show=False):
    """
    -> Calcula o fatorial de um número.
    :param n: O número a ser calculado.
    :param show: (opcional) Mostra ou não a conta.
    :return: O valor do Fatorial de um número n.
    """
    f = 1
    for c in range(n, 0, -1):
        if show:
            print(f'{c}', end='')
            if c != 1:
                print(' x ', end='')
            else:
                print(' = ', end='')
        f *= c
    return f

print(fatorial(5, show=True))
help(fatorial)

##Feito novamente para treinar
def fatorial(numero, show=False):
    """Calcula fatorial de um número e imprime  a sua conta feita opcional.

    Args:
        numero (int): Numero a ser calculado o fatorial
        show (False|True, optional): Mostra ou não a conta '3 x 2 x 1 = 6'.

    Returns:
        int: Resultado do fatorial
    """
    fat = 1
    for cont in range(numero, 0, -1):
        if show:
            print(f'{cont}', end='')
            if cont != 1:
                print(f' x ', end='')
            else:
                print(f' = ', end='')
        fat *= cont
    return fat


print(fatorial(10))
