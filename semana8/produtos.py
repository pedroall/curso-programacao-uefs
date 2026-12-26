produtos = ['arroz', 'feijão', 'macarrão', 'leite', 'café']

print(produtos)

item = input('Digite o nome do produto que deseja remover: ')
if item in produtos:
    produtos.remove(item)
    print('Produto removido com sucesso')
else:
    print('Produto não encontrado')

print(produtos)
