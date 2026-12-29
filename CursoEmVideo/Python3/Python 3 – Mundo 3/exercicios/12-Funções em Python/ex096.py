# Faça um programa que tenha uma função chamada área(), que receba as dimensões de um terreno retangular
# (largura e comprimento) e mostre a área do terreno.
def area(largura, comprimento):
    area = largura * comprimento
    print(f'A área do terreno {largura}x{comprimento} é de {area}m².')


print('Controle de Terrenos')
print('-' * 20)
largura = float(input('Digite a largura do terreno (m): '))
comprimento = float(input('Digite o comprimento do terreno (m): '))
area(largura, comprimento)
