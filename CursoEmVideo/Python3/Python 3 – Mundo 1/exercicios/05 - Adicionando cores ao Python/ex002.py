# Faça um programa que leia o nome de uma pessoa e mostre uma mensagem de boas-vindas
perguntaComputador = '\033[1;31mDigite seu nome?'
nome = input(perguntaComputador + ' \033[m')
print('\033[0;32mBem vindo, \033[0;34m{}\033[0;32m!\033[m'.format(nome))
