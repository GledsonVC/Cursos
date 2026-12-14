# Faça um programa que leia  a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta necessária para pintá-la, sabendo que cada litro de tinta, pinta uma área de  2m²
largura = float(input('Qual é a largura da parede em metros?\n'))
altura = float(input('Qual é a altura da parede em metros?\n'))
area = largura*altura
print('Com a parede:\n{}-metros de largura.\n{}-metros de altura.\nVocê tem um área de {}m².\nSerão necessários {:.3f}Litros de tinta para pintá-la'.format(largura, altura, area, (area/2)))
print('Levando em consideração que 1-Litro de tinha pinta 2m².')