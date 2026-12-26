saldo = float(0)
dinheiro_na_mao = float(1000)

caixa_rodando = True

print(f'Dinheiro na mão: R${dinheiro_na_mao}')
print(f'Saldo: R${saldo}')
while(caixa_rodando):
    print('=========================')
    print(f'''Operações disponiveis:
    • Saldo
    • Saque
    • Deposito
    • Encerrar
    ''')
    operacao = input('Qual operação deseja realizar?')
    operacao = operacao.upper()
    if operacao == 'SALDO':
        print(f'Seu saldo: R${saldo}')
    elif operacao == 'SAQUE':
        sacar = float(input('Quanto você deseja sacar? R$'))
        if sacar >= saldo:
            print('Você precisa ter mais saldo na conta para realizar essa ação.')
        else:
            dinheiro_na_mao = dinheiro_na_mao + sacar
            saldo = saldo - sacar

            print(f'Sacou: R${sacar}')
            print(f'Saldo: R${saldo}')
            print(f'Dinheiro na mão: R${dinheiro_na_mao}')
    elif operacao == 'DEPOSITO':
        depositar = float(input('Quanto você deseja depositar? R$'))
        if depositar >= dinheiro_na_mao:
            print('Você precisa ter mais dinheiro na mão para realizar essa ação.')
        else:
            saldo = saldo + depositar
            dinheiro_na_mao = dinheiro_na_mao - saldo
            print(f'Depositou R${depositar}')
            print(f'Saldo: R${saldo}')
            print(f'Dinheiro na mão: R${dinheiro_na_mao}')
    elif operacao == 'ENCERRAR':
        print('Caixa eletrônico encerrado!')
        caixa_rodando = False
    else:
        print('Operação não reconhecida, tente novamente')
