#Faça um programa que leia o ano de alistamento de um jovem e informe, de acordo com sua idade:
# -Se ele ainda vai se alistar, - Se é a hora de se alistar, - se já passou do tempo do alistamento.
#O programa também deverá mostrar o tempo que falta ou que passou do prazo.
#OBS: Mudei um pouco o programa. Estou pedindo a idade ao invés do ano.

from datetime import date

from numpy.ma.testutils import assert_not_equal

print('Programa de alistamento!')
atual = date.today().year
idade = int(input('Informe o ano do seu nascimento: '))
ano_nasc = atual - idade
if idade < 18:
    saldo = 18 - idade
    print('Quem nasceu em {} tem {} anos em {}! Você deve se alista daqui a {} ano(s)'.format(ano_nasc, idade, atual, saldo))
elif idade > 18:
    saldo = idade - 18
    print('Quem nasceu em {} tem {} anos em {}! Você já deveria ter se alistado a {} ano(s)'.format(ano_nasc, idade, atual, saldo))
elif idade == 18:
    print('Chegou a hora de se alistar!! ')