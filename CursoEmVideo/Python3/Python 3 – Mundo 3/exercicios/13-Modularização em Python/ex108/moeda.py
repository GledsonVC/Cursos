def aumentar(numero = 0, porcentagem = 0):
    resposta = numero + ((numero * porcentagem) / 100)
    return resposta
    

def diminuir(numero = 0, porcentagem = 0):
    resposta = numero - ((numero * porcentagem) / 100)
    return resposta


def dobro(numero = 0):
    resposta  = numero * 2
    return resposta


def metade(numero = 0):
    resposta  = numero / 2
    return resposta


def moeda(numero=0, moeda='R$'):
    return f'{moeda}{numero:.2f}'.replace('.', ',')
