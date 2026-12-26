aluno = {}
nome = input('Digite o nome: ')
aluno['nome'] = nome
idade = int(input('Digite a idade: '))
aluno['idade'] = idade
nota = float(input('Digite a nota: '))
aluno['nota'] = nota

print(aluno)

nova_nota = float(input('Digite a nova nota: '))

aluno['nota'] = nova_nota

print(aluno)
