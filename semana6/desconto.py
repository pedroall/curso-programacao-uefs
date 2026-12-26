receberam = 0
naoReceberam = 0
total = 0

for i in range(5):
    valor = float(input('Qual o valor da compra? '))
    if valor >= 200:
        receberam += 1
        print('Cliente ganhou desconto')
    else:
        naoReceberam += 1
        print('Cliente não ganhou desconto')
    total += valor

print(f'Ganharam desconto: {receberam}')
print(f'Não ganharam desconto: {naoReceberam}')
print(f'Total arrecadado: R$ {total:.2f}')
