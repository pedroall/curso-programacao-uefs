produtos = [
    {
        "nome": "Caderno",
        "preco": 25.00,
        "estoque": 10
    },
    {
        "nome": "Caneta",
        "preco": 3.00,
        "estoque": 20
    },
    {
        "nome": "Mochila",
        "preco": 80.00,
        "estoque": 3
    },
    {
        "nome": "Lápis",
        "preco": 2.50,
        "estoque": 30
    },
    {
        "nome": "Borracha",
        "preco": 1.50,
        "estoque": 15
    }
]

escolha = ''

while escolha != '4':
    print('===== PAPELARIA =====')
    print('1 - Ver produtos')
    print('2 - Buscar produto')
    print('3 - Ver produtos com menos de 5 unidades em estoque')
    print('4 - Sair')

    escolha = input('Escolha uma opção: ')

    if escolha == '1':
        for produto in produtos:
            nome = produto['nome']
            preco = produto['preco']
            estoque = produto['estoque']
            print(f'{nome} | Preço: R$ {preco:.2f} | Estoque: {estoque}')
    elif escolha == '2':
        produto_a_procurar = input('Digite o nome do produto a procurar: ')
        achado = False
        for produto in produtos:
            nome = produto['nome']
            if produto_a_procurar == nome:
                preco = produto['preco']
                estoque = produto['estoque']
                print(f'{nome} | Preço: R$ {preco:.2f} | Estoque: {estoque}')
                achado = True
        if achado == False:
            print('Produto não encontrado!')
    elif escolha == '3':
        for produto in produtos:
            nome = produto['nome']
            preco = produto['preco']
            estoque = produto['estoque']
            if estoque < 5:
                print(f'{nome} | Preço: R$ {preco:.2f} | Estoque: {estoque}')
    elif escolha == '4':
        print('Saindo...')
    else:
        print('Opção inválida!')
