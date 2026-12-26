notas = []

for i in range(6):
    numero = float(input('Digite uma nota: '))
    notas.append(numero)

maior_numero = notas[0]
menor_numero = notas[0]

for num in notas:
    if num > maior_numero:
        maior_numero = num
    elif num < menor_numero:
        menor_numero = num

total = len(notas)
notas.sort()

print('Maior nota: ', maior_numero)
print('Menor nota: ', menor_numero)
print('Total de notas: ', total)
print('Notas ordenadas: ', notas)
