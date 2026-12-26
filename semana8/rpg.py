lista = ['espada', 'poção', 'escudo']

print('Equipamento inicial: ', lista)

lista.append('arco')
lista.append('poção')
lista.remove('escudo')
lista.append('armadura')

print('Equipamento final: ', lista)
total = len(lista)

print('Total de itens: ', total)
