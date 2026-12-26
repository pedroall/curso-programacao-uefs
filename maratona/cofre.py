import random

senha = random.randint(1,10)

acertou = False
for i in range(1, 5 + 1):
    tentativa = int(input(f'{i} | tentativa: '))
    if senha == tentativa:
        print(f'Acertou em {i} tentativas')
        acertou = True
        break
    elif senha > tentativa:
        print('Maior')
    else:
        print('Menor')

if acertou == False:
    print('Cofre bloqueado')