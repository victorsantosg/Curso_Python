#Escreva um programa que leia um número inteiro qualquer e peça para o usuário
#escolher qual será a base de conversão. 1 - binário, 2 - octal, 3 - hexadecimal.

num_lido = int(input('Digite o número que você quer converter: '))
print('Escolha a opção de conversão: ')
base_conver = int(input('[1] - Binário \n[2] - Octal \n[3] - Hexadeciamal: \nEscolha: '))

if base_conver == 1:
    print('Número binário: {}'.format(bin(num_lido)[2:]))
elif base_conver == 2:
    print('Número em Octal: {}'.format(oct(num_lido)[2:]))
elif base_conver == 3:
    print('Número em hexadecimal: {}'.format(hex(num_lido)[2:]))
else: print('Valor inválido!!')