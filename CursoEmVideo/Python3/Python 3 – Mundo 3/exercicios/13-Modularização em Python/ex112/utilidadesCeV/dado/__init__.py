def leiaDinheiro(numero):
    while True:
        valor = input(numero).replace(',', '.').strip()
        if valor.isalpha() or valor == '':
            print(f'\033[31mErro: "{valor}" é um preço inválido!\033[m')
        else:
            break
    return float(valor)


def leiaInt(numero_int):
    while True:
        valor = input(numero_int).strip()
        if valor.isnumeric():
            valor = int(valor)
            break
        else:
            print('\033[31mErro! Digite um número inteiro válido!\033[m')
    return valor