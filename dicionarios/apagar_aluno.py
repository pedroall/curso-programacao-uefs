aluno = { 'nome': 'Aluno Exemplo', 'idade': 20, 'cidade': 'Cidade Exemplo' }

print(aluno)

chave = input('Digite a chave que deseja remover: ')

if chave in aluno:
    aluno.pop(chave)
    print('Informação removida com sucesso')
else:
    print('Informação não encontrada')

print(aluno)
