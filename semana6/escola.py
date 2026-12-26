n = int(input('Quantos alunos tem na sala? '))

for i in range(1, n + 1):
    nome = input('Nome do aluno: ')
    nota1 = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))
    nota3 = float(input('Nota 3: '))

    media = (nota1 + nota2 + nota3) / 3
    print(f'Média de {nome}: {media:.2f}')

    if media <= 3:
        print('Reprovado')
    elif media < 7:
        print('Recuperação')
    else:
        print('Aprovado')
