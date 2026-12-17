# Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa.
# Pergunte o valor da casa, o salário do comprador e em quantos anos ele vai pagar.
# A prestação mensal não pode exceder 30% do salário ou então o empréstimo será negado.
import math
valorCasa = float(input('Qual o valor da casa? R$ '))
salario = float(input('Qual o salário do comprador? R$ '))
anos = int(input('Quantos anos deseja pagar a casa? '))
valorPrestacao = valorCasa / (anos * 12) # calculo para valor da prestação mensal por ano
if valorPrestacao > (salario * (30 / 100)): # verificação da prestação 30% do salario
    print('\033[31mNÃO APROVADO\033[m\nEmprestimo  não consedido')
    print('Valor da prestação \033[31mR${:.2f}\033[m . Ultrapassa 30% do seu salario \033[32mR${:.2f}\033[m'.format(valorPrestacao, salario))
else:
    print('\033[32mAPROVADO\033[m\nEmprestimo  consedido')
    print('A casa no valor de \033[31mR${}\033[m ficará com prestação de \033[32mR${:.2f}\033[m ao mês'.format(valorCasa, valorPrestacao))
