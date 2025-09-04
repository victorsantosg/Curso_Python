#Faça um algoritmo que leia o preço de um produto e mostre seu novo preço com 5% de desconto.

preço_p = float(input('Digite o preço do produto: R$'))

desc = (preço_p * 5 / 100)
valor_f = preço_p - desc

print('Valor inicial: R${:.2f} \nValor descontado: R${:.2f} \nValor com desconto de 5%: {:.2f}R$'.format(preço_p, desc, valor_f))