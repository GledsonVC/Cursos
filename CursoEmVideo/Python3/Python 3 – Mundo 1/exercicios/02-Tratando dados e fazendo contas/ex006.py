# Crie um algoritimo que leia um número e mostre o seu dobro, triplo e raiz quadrada.
numero = int(input('Digite um número: '))
dobro = numero*2
triplo = numero*3
raiz = numero ** (0.5)
print('O numero: {}\n'
      'tem como dobro: {}\n'
      'tem como o triplo: {}\n'
      'sua raiz quadrada: {:.2f}'
      .format(numero, dobro, triplo, raiz))
print('Raiz usando comando pow {:.2f}'.format(pow(numero, (1/2))))
