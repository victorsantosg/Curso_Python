#Escreva um programa que leia dois números inteiros e compare-os, mostrando na tela a mensagem:
# - O primeiro valor é maior, - o segundo valor é maior, - não existe valor maior, os dois são iguais.

n1 = int(input('Digite o primeiro número: '))
n2 = int(input('Digite o segundo número: '))

if n1 > n2:
    print('O primeiro valor: {} é maior que o segundo: {}'.format(n1, n2))
elif n2 > n1:
    print('O segundo valor: {} é maior que o primeiro: {}'.format(n2, n1))
else: print('Não existe valor maior, os dois são iguais!')