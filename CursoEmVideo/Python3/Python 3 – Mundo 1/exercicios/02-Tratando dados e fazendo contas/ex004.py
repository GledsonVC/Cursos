# Faça um programa que leia algo pelo teclado e mostre na tela o seu tipo primitivo e todas informações possíveis sobre ele.
n = input('Digite algo: ')
print('O tipo primitivo desse valor é', type(n))
print('É um número? ', n.isnumeric())
print('É uma alfabético? ', n.isalpha())
print('Os caracteres pertence a tabela ASCII', n.isascii())
print('É alfanumerico? ', n.isalnum())
print('Só tem maiúsculas', n.isupper())
print('Só tem minúsculas', n.islower())
print('Só tem espaço? ', n.isspace())
print('Esta como nome próprio', n.istitle())
print('É Decimal', n.isdecimal())

