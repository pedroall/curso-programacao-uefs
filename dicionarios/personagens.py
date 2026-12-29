personagens = [
    {
        "nome": "Kael",
        "nivel": 10,
        "classe": "Guerreiro"
    },
    {
        "nome": "Luna",
        "nivel": 15,
        "classe": "Mago"
    },
    {
        "nome": "Ryu",
        "nivel": 8,
        "classe": "Arqueiro"
    },
    {
        "nome": "Nina",
        "nivel": 12,
        "classe": "Curandeira"
    },
    {
        "nome": "Dante",
        "nivel": 20,
        "classe": "Guerreiro"
    }
]

personagem = input("Nome do personagem a procurar: ")
achado = False
for p in personagens:
    nome = p['nome']
    if nome == personagem:
        print(p)
        achado = True

if achado == False:
    print('Personagem não encontrado.')
