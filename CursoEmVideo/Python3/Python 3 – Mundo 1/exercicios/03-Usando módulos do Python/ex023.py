# Faça um programa que leia um número de 0 a 9999 e mostre na tela cada um dos dígitos separados.

# Matematicamente
numero = int(input('Digite um número: '))
print('Unidade de {} é {}'.format(numero, numero % 10))
print('Dezena de {} é {}'.format(numero, ((numero // 10) % 10)))
print('Centena de {} é {}'.format(numero, ((numero // 100)) % 10))
print('Milhar de {} é {}'.format(numero, ((numero // 1000) % 10)))

# String porem dá erro se não for milhar
numero = str(input('Digite um número: '))
print('Unidade de {} é {}'.format(numero, (numero[3])))
print('Dezena de {} é {}'.format(numero, (numero[2])))
print('Centena de {} é {}'.format(numero, (numero[1])))
print('Milhar de {} é {}'.format(numero, (numero[0])))
