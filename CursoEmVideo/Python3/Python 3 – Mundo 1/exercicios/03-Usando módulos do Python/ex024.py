# Crie um programa que leia o nome de uma cidade diga se ela começa ou não com o nome "SANTO".
cidade = str(input('Digite o nome da cidade: ').strip())
cidade = cidade.split()
print('Primeiro nome da cidade é = {}.'.format(cidade[0].upper()))
print('É {} que o primeiro nome é SANTO'.format('SANTO' in cidade[0].upper()))
