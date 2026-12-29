rodando = True
total = 0

nome_mais_velho = ''
idade_mais_velho = 0
nome_mais_novo = ''
idade_mais_novo = 0

while rodando:
    nome = input('Digite o nome do cliente: ')
    idade = int(input('Digite a idade do cliente: '))

    if total == 0:
        nome_mais_velho = nome
        idade_mais_velho = idade
        nome_mais_novo = nome
        idade_mais_novo = idade
    else:
        if idade > idade_mais_velho:
            idade_mais_velho = idade
            nome_mais_velho = nome
        if idade < idade_mais_novo:
            idade_mais_novo = idade
            nome_mais_novo = nome

    total += 1

    continuar = input('Deseja continuar? (S/N)')
    continuar = continuar.upper()
    if continuar == 'S':
        rodando = True
    elif continuar == 'N':
        rodando = False
    else:
        print('Resposta inválida, digite S ou N')

print(f'Cliente mais velho: {nome_mais_velho} ({idade_mais_velho} anos)')
print(f'Cliente mais novo: {nome_mais_novo} ({idade_mais_novo} anos)')
print(f'Total de clientes cadastrados: {total}')
