compras = ['arroz', 'feijão', 'carne', 'leite']

print(compras)

compras.append('café')
compras.append('açúcar')

compras.remove('carne')

compras.insert(0, 'pão')

print(compras)

total = len(compras)

print(f'Total de compras: {total}')
