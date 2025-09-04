#Pergunte a quantidade de km percorridos por um carro alugado e a quantidade de dias pelos
# quais ele foi alugado. Calcule o preço a pagar, sabendo que o carro custa R$60 por dia
# e R$0.15 por km rodado.

km_p = float(input('Quantidade de km percorridos: '))
dias_p = float(input('Quantidade de dias: '))

p_dias = 60 * dias_p
p_km = 0.15 * km_p
v_total = p_dias + p_km

print('Você rodou: {}km por {} dias. Segue valores:'.format(km_p, dias_p))
print('Valor por dias percorridos: R${:.2f} \nPor Km rodados: R${:.2f} \nValor total a ser pago: R${:.2f}'.format(p_dias, p_km, v_total))