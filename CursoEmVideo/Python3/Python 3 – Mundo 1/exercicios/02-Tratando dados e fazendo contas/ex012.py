# Faça um algoritimo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto.
preco = float(input('Digite o preço do produto: R$'))
print('O preço do produto R${:.2f} com 5% de desconto é R${:.2f}'.format(preco, preco - (preco * (5 / 100))))
