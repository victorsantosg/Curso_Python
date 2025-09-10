#Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço normal e
#condição de pagamento.
#-A vista dinheiro/cheque: 10% de desconto.
#-A vista no cartão: 5% de desconto.
#-Em até 2x no cartão: preço normal.
#-3x ou mais no cartão: 20% de juros.

preço_pro = float(input('Qual o preço do produto? R$'))
print('Escolha a opção de pagamento:')
cond_pag = int(input('1 - Dinhero/cheque à vista. \n2 - A vista no cartão. \n3 - 2x no cartão. \n4 - 3x ou mais no cartão. \nOpção escolhida: '))

opção_1 = preço_pro - (preço_pro * 10) / 100
opção_2 = preço_pro - (preço_pro * 5) / 100
opção_3 = preço_pro
opção_4 = preço_pro + (preço_pro * 20) / 100

if cond_pag == 1:
    print('Valor do produto: R${:.2f}. Valor do pagamento a vista com desconto de 10%: R${:.2f}'.format(preço_pro,opção_1))
elif cond_pag == 2:
    print('Valor do produto: R${:.2f}. Valor do pagamento a vista no cartão com desconto de 5%: R${:.2f}'.format(preço_pro,opção_2))
elif cond_pag == 3:
    print('Valor do produto: R${:.2f}. Valor do pagamento em até duas vezes no cartão: R${:.2f}'.format(preço_pro,opção_3))
elif cond_pag == 4:
    print('Valor do produto: R${:.2f}. Valor do pagamento em 3x ou mais no cartão com juros de 20%: R${:.2f}'.format(preço_pro,opção_4))
else: print('Opção inválida!!')