# Faça um programa que mostre na tela uma contagem regressiva para o estouro de fogos de artifício,
# indo de 10 até 0, com uma pausa de 1 segundo entre eles.
from time import sleep
for contador in range(10, -1, -1):
    print(contador)
    sleep(1)
print('\U0001F386 \U0001F387 \U0001F4A5 \U0001F386 \U0001F387 \U0001F4A5')