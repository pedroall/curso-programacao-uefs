numeros = int(input('Digite um número'))

total = 0
numeroAtual = 1

for i in range(numeros):
    print(total)
    soma = total + numeroAtual
    total = numeroAtual
    numeroAtual = soma
