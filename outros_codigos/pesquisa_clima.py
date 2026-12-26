calor = 0
frio = 0

rodando = True

while(rodando):
    resposta = input('Você prefere frio ou calor?')

    if resposta == "calor":
        calor += 1
    elif resposta == "frio":
        frio += 1
    else:
        print('Resposta inválida, digite frio ou calor.')

    continuar = input('Deseja continuar? (S/N)')
    continuar = continuar.upper()

    if continuar == 'S':
        rodando = True
    elif continuar == 'N':
        rodando = False
    else:
        print('Resposta inválida, Digite S ou N')
if calor > frio:
    print(f'{calor} pessoas preferiram calor')
elif frio > calor:
    print(f'{frio} pessoas preferiram frio')
else:
    print(f'{frio} pessoas gostaram de frio e {calor} gostaram de calor igualmente.')

