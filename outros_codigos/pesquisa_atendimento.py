rodando = True

perguntados = 0

nota_pessima = 0
nota_ruim = 0
nota_media = 0
nota_boa = 0
nota_muito_boa = 0

while rodando == True:
    print('''=====MENU DE NOTAS=====
- Digite o numero correspondente a nota do atendimento
    1. Nota pessima
    2. Nota ruim
    3. Nota media
    4. Nota boa
    5. Nota muito boa''')
    nota = int(input('Qual sua nota para o atendimento?'))
    if nota == 1:
        nota_pessima += 1
    elif nota == 2:
        nota_ruim += 1
    elif nota == 3:
        nota_media += 1
    elif nota == 4:
        nota_boa += 1
    elif nota == 5:
        nota_muito_boa += 1

    if nota < 1 or nota > 5 :
        print('Resposta inválida, tente novamente.')
    else:
        print('Obrigado pela sua resposta')
        perguntados += 1

    continuar = input('Deseja continuar? (S ou N)')
    continuar = continuar.upper()

    if continuar == 'S':
        rodando = True
    elif continuar == 'N':
        rodando = False
    else:
        print('Resposta invalida, tente novamente')

print(f'{perguntados} responderam a pesquisa')
print(f'''Notas pessimas: {nota_pessima}
Notas ruins: {nota_ruim}
Notas medias: {nota_media}
Notas boas: {nota_boa}
Notas muito boas: {nota_muito_boa}''')
print(f'{nota_pessima + nota_ruim} votaram com notas ruins.')
print(f'{nota_boa + nota_muito_boa} votaram com notas boas.')
