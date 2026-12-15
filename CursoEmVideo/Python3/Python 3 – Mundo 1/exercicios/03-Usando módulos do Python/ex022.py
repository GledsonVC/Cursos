# Crie um programa que leia o nome completo de uma pessoa e mostre: 
# - O nome com todas as letras maiúsculas e minúsculas.
# - Quantas letras ao todo (sem considerar espaços).
# - Quantas letras tem o primeiro nome.

nome = str(input('Digite seu nome completo: ').strip())
# Gledson vasconcellos cavalheiro
print('Todas letras maiúscula\n' + nome.upper())
print('Todas letras minúsculas\n' + nome.lower())
print('O nome {}, contem {} letras'.format(nome, (len(nome) - nome.count(' '))))
# print('Seu primeiro nome tem {} leras'.format(nome.find(' ')))
print('O primeiro nome é {} e contem {} letras'.format(nome.split()[0], len(nome.split()[0])))
