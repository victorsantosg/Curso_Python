#Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu aumento.
#Para salários superiores a R$1.250,00 calcule um aumento de 10%.
#Para os inferiores ou iguais, o aumento é de 15%.

salario = float(input('Digite o seu salário atual:R$ '))

if salario > 1250:
    sal_sup = (salario * 10) / 100
    sal_sup = sal_sup + salario
    print('Seu salário era R${:.2f} e agora após o aumento de 10% R${:.2f}'.format(salario, sal_sup))
else:
    sal_inf = (salario * 15) / 100
    sal_inf = sal_inf + salario
    print('Seu salaro era R${:.2f} e agora após o aumento de 15% R${:.2f}'.format(salario, sal_inf))