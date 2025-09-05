#Leia o nome completo de uma pessoa e mostre:
#O nome com todas as letras maiusculas. O nome com todas minusculas.
#Quantas letras ao to12 (sem contar os espaços)
#E quantas letras tem o primeiro nome.

nome = str(input('Digite seu nome completo: ')).strip()
print('Analisando seu nome...')
print('Seu nome em maisculas é: {}'.format(nome.upper())) #Todas as letras maiusculas
print('Seu nome em minusculas é: {}'.format(nome.lower())) #Todas as letras minúculas.
print('Seu nome tem {} letras ao todo.'.format(len(nome) - nome.count(' ')))
print('Seu primeiro nome tem {} letras.'.format(nome.find(' ')))