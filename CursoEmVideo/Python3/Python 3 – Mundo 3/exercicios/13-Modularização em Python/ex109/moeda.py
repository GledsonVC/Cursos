def aumentar(numero=0, porcentagem=0, formato=False):
    resposta = numero + ((numero * porcentagem) / 100)
    if formato is False:
        return resposta
    else:
        return moeda(resposta)
    

def diminuir(numero=0, porcentagem = 0, formato=False):
    resposta = numero - ((numero * porcentagem) / 100)
    return resposta if formato is False else moeda(resposta)


def dobro(numero = 0, formato=False):
    resposta  = numero * 2
    return resposta if formato is False else moeda(resposta)


def metade(numero = 0, formato=False):
    resposta  = numero / 2
    return resposta if formato is False else moeda(resposta)


def moeda(numero=0, moeda='R$'):
    return f'{moeda}{numero:.2f}'.replace('.', ',')
