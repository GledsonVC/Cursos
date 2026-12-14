# Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.
# importando da biblioteca de matemática a função radianos, seno, coseno, tangente
# importando radianos pois as funsões não são em graus sentigrados para calcular seno coseno e tangente
from math import radians, sin, cos, tan
angulo = float(input('Digite o angulo que vc deseja: '))
anguloRadianos = radians(angulo)
print('O angulo de {} tem o seno de {:.2f}'.format(angulo, sin(anguloRadianos)))
print('O angulo de {} tem o coseno de {:.2f}'.format(angulo, cos(anguloRadianos)))
print('O angulo de {} tem a tangente de de {:.2f}'.format(angulo, tan(anguloRadianos)))
