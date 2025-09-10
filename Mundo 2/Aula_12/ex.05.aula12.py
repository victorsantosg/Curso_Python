#Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando no final:
# - Média abaixo de 5.0: Reprovado! - Média entre 5.0 e 6.9: Recuperação! Média 07 ou superior: Aprovado!

nota_1 = float(input('Digite a primeira nota: '))
nota_2 = float(input('Digite a segunda nota: '))

media = (nota_1 + nota_2) / 2

if media < 5:
    print('Sua média foi: {}. REPROVADO!'.format(media))
elif (media >= 5) and (media < 7):
    print('Sua média foi: {}. RECUPERAÇÃO!'.format(media))
elif media >= 7:
    print('Sua média foi: {}. APROVADO'.format(media))
else: print('Valor inválido!')