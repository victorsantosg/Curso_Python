#Faça um programa que leia um ano qualquer e mostre se ele é Bissexto.

# import calendar
#
# ano = int(input('Digite um ano: '))
#
# if calendar.isleap(ano):
#     print('É um ano Bissexto!')
# else:
#     print('Não é um ano Bissexto!')

#--------------------------------------------------------------------------------
from datetime import date

ano = int(input('Qual ano você quer analisar? Coloque 0 para analisar o ano atual: '))
if ano == 0:
    ano = date.today().year
if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    print('{} É um ano Bissexto!'.format(ano))
else:
    print('{} Não é um ano Bissexto!'.format(ano))
