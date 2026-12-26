fila = ['Ana', 'Carlos', 'Mariana']

rodando = True
while rodando:
    escolha = input('''
===== FILA DE ATENDIMENTO =====
1 - Adicionar pessoa à fila
2 - Atender próxima pessoa
3 - Remover uma pessoa da fila
4 - Exibir fila
5 - Sair
Escolha uma opção: ''')

    if escolha == '1':
        nome = input('Digite o nome da pessoa a ser adicionada: ')
        fila.append(nome)
        print(f'{nome} adicionado à fila')
    elif escolha == '2':
        if len(fila) > 0:
            nome = fila.pop(0)
            print(f'{nome} foi atendido')
        else:
            print('Não há pessoas aguardando atendimento')
    elif escolha == '3':
        nome = input('Digite o nome da pessoa a ser removida: ')
        if nome in fila:
            fila.remove(nome)
            print(f'{nome} removido da fila')
        else:
            print(f'{nome} não foi encontrado na fila')
    elif escolha == '4':
        print(fila)
    elif escolha == '5':
        print('Encerrando...')
        rodando = False
    else:
        print('Opção inválida, tente novamente!')
