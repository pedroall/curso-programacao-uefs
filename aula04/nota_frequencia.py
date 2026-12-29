nota = float(input('Qual a nota do aluno? '))

if nota >= 7:
    frequencia = float(input('Qual a frequência do aluno? '))
    if frequencia >= 75:
        print('Aluno aprovado')
    else:
        print('Aluno reprovado por falta')
else:
    print('Aluno reprovado')
