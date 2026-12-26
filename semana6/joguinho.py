from random import randint
numero = randint(1, 100+1)

nome1= input('Qual seu nome?')
nome2= input('Qual seu nome?')

for i in range(1, 1000 + 1):
    tentativa = int(input(f'{nome1} digite um número:'))
    if(tentativa == numero):
        print('ACERTOU!')
        break
    elif(numero > tentativa):
        print('Numero é maior')
    elif(numero < tentativa):
        print('Numero é menor')
    
    tentativa2 = int(input(f'{nome2} digite um número:'))
    if(tentativa2 == numero):
        print('ACERTOU!')
        break
    elif(numero > tentativa2):
        print('Numero é maior')
    elif(numero < tentativa2):
        print('Numero é menor')
