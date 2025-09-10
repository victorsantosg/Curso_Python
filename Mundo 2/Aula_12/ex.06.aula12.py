#A confederação nacional de natação precisa de um programa que leia o ano de nascimento de um atleta
#e mostre sua categoria, de acordo com a idade: Até nove anos: MIRIM, até 14 anos: INFANTIL, até 19 anos: JUNIOR,
#Até 20 anos: SÊNIOR, acima: MASTER
from datetime import date
ano_nasc = int(input('Digite seu ano de nascimento: '))

ano_hoje = date.today().year
idade = ano_hoje - ano_nasc

if idade <= 9:
    print('Por você ter {} anos de idade, você é um atleta: MIRIM'.format(idade))
elif idade <= 14:
    print('Por você ter {} anos de idade, você é um atleta: INFANTIL'.format(idade))
elif idade <= 19:
    print('Por você ter {} anos de idade, você é um atleta: JUNIOR'.format(idade))
elif idade == 20:
    print('Por você ter {} anos de idade, você é um atleta: SÊNIOR'.format(idade))
elif idade > 20:
    print('Por você ter {} anos de idade, você é um atleta: MASTER'.format(idade))
else: print('Valor inválido!!')


