materiais = {
    "Caderno": 25.00,
    "Lápis": 2.50,
    "Caneta": 3.00,
    "Borracha": 1.50,
    "Mochila": 80.00
}

for nome in materiais:
    valor = materiais[nome]
    if valor > 20:
        print(nome, valor)
