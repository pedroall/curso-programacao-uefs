tem_convite = str(input('Você tem um convite para a festa?'))

if tem_convite == 'sim':
    idade = int(input('Qual sua idade?'))
    if idade >= 7 and idade <= 14:
        print('Certo, pode entrar na festa')
    else:
        print('Desculpe, mas com essa idade não pode entrar...')
elif tem_convite == 'não':
    print('Desculpe, mas não tendo um convite não é possivel entrar na festa.')
else:
    print('Responda apenas com "sim" ou "não"')
