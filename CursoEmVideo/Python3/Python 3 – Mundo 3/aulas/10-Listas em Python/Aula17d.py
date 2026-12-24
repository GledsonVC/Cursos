# ao igualar uma lista em outra o python cria uma ligação entre as duas listas
# e fazendo uma lista receber todas as listagem de outra
a = [2, 3, 4, 7]
b = a       # igualando e fazendo ligação
c = a[:]    # recebendo apenas os valores
b[2] = 8
c[2] = 9
print(f'Lista A: {a}')  #   'Lista A: [2, 3, 8, 7]'
print(f'Lista B: {b}')  #   'Lista A: [2, 3, 8, 7]'
print(f'Lista C: {c}')  #   'Lista C: [2, 3, 9, 7]'
