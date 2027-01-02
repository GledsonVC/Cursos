def aumentar(numero=0, porcentagem=0, formato=False):
    """Calcula um aumento de um determinado preço retornando o resultado com ou sem formatação

    Args:
        numero (int/float, optional): O preço que quer reajustar. Defaults to 0.
        porcentagem (int, optional): Qual porcentagem de aumento. Defaults to 0.
        formato (bool, optional): Quer saida formatada ou não. Defaults to False.

    Returns:
        float: O valor reajustado com aumento, com ou sem formatação
    """
    resposta = numero + ((numero * porcentagem) / 100)
    if formato is False:
        return resposta
    else:
        return moeda(resposta)
    

def diminuir(numero=0, porcentagem = 0, formato=False):
    """Calcula um redução de um determinado preço retornando o resultado com ou sem formatação

    Args:
        numero (int/float, optional): O preço que quer reajustar. Defaults to 0.
        porcentagem (int, optional): Qual porcentagem de redução. Defaults to 0.
        formato (bool, optional): Quer saida formatada ou não. Defaults to False.

    Returns:
        float: O valor reajustado com a redução, com ou sem formatação
    """
    resposta = numero - ((numero * porcentagem) / 100)
    return resposta if formato is False else moeda(resposta)


def dobro(numero = 0, formato=False):
    """Calcula o dobro de um determinado preço retornando o resultado com ou sem formatação
    
        Args:
            numero (int/float, optional): O preço que quer reajustar. Defaults to 0.
            formato (bool, optional): Quer saida formatada ou não. Defaults to False.
    
        Returns:
            float: O valor dobrado, com ou sem formatação
        """
    resposta  = numero * 2
    return resposta if formato is False else moeda(resposta)


def metade(numero = 0, formato=False):
    """Calcula a metade de um determinado preço retornando o resultado com ou sem formatação

    Args:
        numero (int/float, optional): O preço que quer reajustar. Defaults to 0.
        formato (bool, optional): Quer saida formatada ou não. Defaults to False.

    Returns:
        float: A metade do valor, com ou sem formatação
    """
    resposta  = numero / 2
    return resposta if formato is False else moeda(resposta)


def moeda(numero=0, moeda='R$'):
    """Formata o numero do padrão Ingles "." para Brasileiro utilizando ","

    Args:
        numero (int/float, optional): O preço que quer reajustar. Defaults to 0.
        moeda (str, optional): Tipo da Moeda. Defaults to 'R$'.

    Returns:
        float: Do formato R$123.45 para R$123,45
    """
    return f'{moeda}{numero:.2f}'.replace('.', ',')


def resumo(numero=0, acrescimo=0, reducao=0):
    """Imprime um resumo de (acrescimo, reducao, dobro, metade)

    Args:
        numero (int/float, optional): O preço que quer reajustar. Defaults to 0.
        acrescimo (int, optional): Taxa de acrescimo. Defaults to 0.
        reducao (int, optional): Taxa de redução. Defaults to 0.
    """
    from utilidadesCeV import dado
    print(f'Aumento de {acrescimo}% do valor {moeda(numero)}, fica {aumentar(numero, acrescimo, True)}')
    print(f'Diminuição de {reducao}% do valor {moeda(numero)}, fica {diminuir(numero, reducao, True)}')
    desejo = ' '
    while desejo not in 'SN':
        desejo = str(input(f'Deseja calcular uma taxa diferente de acrecimo {acrescimo}% e redução {reducao}% [S/N]? ')).strip().upper()[0]
        if desejo == 'S':
            acrescimo = dado.leiaInt('Digite valor para o acrescimo: ')
            reducao = dado.leiaInt('Digite um valor para redução: ')
            print(f'Aumento de {acrescimo}% do valor {moeda(numero)}, fica {aumentar(numero, acrescimo, True)}')
            print(f'Diminuição de {reducao}% do valor {moeda(numero)}, fica {diminuir(numero, reducao, True)}')
            desejo = ' '
        elif desejo == 'N':
            break
    print(f'O dobro de {moeda(numero)} é {dobro(numero, True)}')
    print(f'A metade de {moeda(numero)} é {metade(numero, True)}')
