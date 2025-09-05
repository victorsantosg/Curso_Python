nome=input('Qual o seu nome: ')
idade=input('Qual sua idade: ')
peso=input('Qual o seu peso: ')

print('Olá, ',nome,'. Tudo bom?', 'Seu peso é: ',peso, 'E sua idade é: ',idade)

confirma=input('Poderia nos confirmar essas informações? ')

if confirma == "confirmo":
    print("Obrigado por confirmar!")
else: print("Lamento!")    
    


