alunos = [
    {
        "nome": "Aluno 1",
        "idade": 18,
        "nota": 7.5
    },
    {
        "nome": "Aluno 2",
        "idade": 19,
        "nota": 6.0
    },
    {
        "nome": "Aluno 3",
        "idade": 20,
        "nota": 9.0
    }
]

print(alunos)

for aluno in alunos:
    nome = aluno['nome']
    idade = aluno['idade']
    nota = aluno['nota']
    print(f'{nome} de idade {idade} e nota {nota}')

print('===========================')
alunoum = alunos[0]
alunodois = alunos[1]
alunotres = alunos[2]

print('Nome: ', alunoum['nome'])
print('Idade: ', alunodois['idade'])
print('Nota: ', alunotres['nota'])
