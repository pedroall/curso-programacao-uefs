produtos = { 'Arroz': 25.00, 'Feijão': 8.50, 'Macarrão': 5.00, 'Leite': 6.50, 'Café': 15.00 }

print('Produtos: ')
for chave in produtos.keys():
    print(chave)

print('Preços: ')
for preco in produtos.values():
    print(preco)

print('Produtos e preços: ')
for chave, valor in produtos.items():
    print(f'{chave} : R$ {valor:.2f}')
