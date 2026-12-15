# Escreva um programa que leia a velocidade de um carro. Se ele ultrapassar 80Km/h,
# mostre uma mensagem dizendo que ele foi multado.
# A multa vai custar R$7,00 por cada Km acima do limite.
velocidade = float(input('Qual a velocidade atual do carro? '))
if velocidade > 80:
    print('\033[1;33;41mMULTADO!\033[m Você excedeu o limite permitido que é de \033[32m80Km/h\033[m')
    multa = (velocidade - 80) * 7
    print('Você deve pagar uma multa de R$\033[1;33;41m{:.2f}\033[m!'.format(multa))
print('Bom dia! \033[32mDirija com segurança!\033[m')
