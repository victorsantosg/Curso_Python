#Desenvolva um programa que pergunte a distância de uma viagem em km.
#Calcule o preço da passagem cobrando R$0,50 por km para viagens de até 200 km
#E R$0,45 para viagens mais longas.
val_ate = 0,50
val_acima = 0,45

val_cliente  = float(input('Quantos km você rodará? '))

if val_cliente <= 200:
    valor_ate = val_cliente * 0.50
    print('Valor por km a ser pago para viagens até 200km: R${:.2f}'.format(valor_ate))
else:
    valor_acima = val_cliente * 0.45
    print('Valor por km a ser pago para viagens mais longas: R${:.2f}'.format(valor_acima))