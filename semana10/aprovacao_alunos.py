alunos = {
    "Carlos": 10.0,
    "Ana": 9.5,
    "Julia": 4.5,
    "Tiago": 3.0,
    "Cristiano": 8.0
}

aprovados = 0
reprovados = 0

for aluno in alunos.keys():
    nota = alunos[aluno]
    if nota >= 5:
        aprovados += 1
        print(aluno, 'aprovado')
    else:
        reprovados += 1
        print(aluno, 'reprovado')

print(f'Aprovados: {aprovados}')
print(f'Reprovados: {reprovados}')
