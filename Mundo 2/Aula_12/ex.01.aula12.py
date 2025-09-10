# Escreva um programa para aprovar um emprestimo bancário para a
# compra de uma casa. O programa vai perguntar o valor da casa,
# o salário do comprador e em quantos anos ele vai pagar.
# Calcule o valor da prestação mensal, sabendo que ela não pode
# exceder 30% salário ou então o empréstimo será negado.

print('-'*20)
print('Olá, vamos recolher as informações para a aprovação do seu emprestimo!!')
print('-'*20)

val_casa = float(input('Digite o valor da casa: R$'))
sal_comprador = float(input('Digite o valor do seu salário: R$'))
anos_pag = int(input('Em quantos anos pretende pagar? '))

prestacao = val_casa / (anos_pag * 12)
print('Para pagar uma casa de R${:.2f} em {} anos'.format(val_casa, anos_pag), end='')
print(' a prestação será de {:.2f}'. format(prestacao))

sal_desconto = (sal_comprador * 30) / 100

if prestacao <= sal_desconto:
    print('Empréstimo pode ser CONCEDIDO')
else:
    print('Emprestimo NEGADO!')