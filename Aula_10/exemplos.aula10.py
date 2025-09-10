#Exemplos de uso do IF ELSE

nome = str(input('Qual o seu nome? '))

if nome == 'Victor':
    print('Que nome lindo você tem!')
else:
    print('Seu nome é bem comum!')
print('Bom dia, {}!'.format(nome))

#---------------------------------------------------------#

n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
m = (n1 + n2) / 2
if m < 7:
    print('Você está de recuperação!')
else:
    print('Parabéns, você passou de ano!')
print('Sua média final é: {}'.format(m))
