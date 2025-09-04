#Leia o salário de um funcionário de mostre seu novo salário com 15% de aumento.

salario = float(input('Digite seu salário: R$'))

novo = (salario * 15 / 100) + salario

print('Seu novo salário anterior era: R${:.2f} \nCom aumento de 15% agora é: {:.2f}R$'.format(salario, novo))