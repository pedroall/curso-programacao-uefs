produtos = [
    {
        "nome": "Caderno",
        "estoque": 10
    },
    {
        "nome": "Caneta",
        "estoque": 25
    },
    {
        "nome": "Mochila",
        "estoque": 5
    },
    {
        "nome": "Lápis",
        "estoque": 30
    },
    {
        "nome": "Borracha",
        "estoque": 15
    }
]

for i in range(len(produtos)):
    produto = produtos[i]
    if produto['nome'] == 'Mochila':
        produto['estoque'] += 20

print(produtos)
