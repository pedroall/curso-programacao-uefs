def somarlista(numeros):
    soma = 0
    for numero in numeros:
        if numero > 0 and (numero % 1) == 0:
            soma += 1
    return soma

lista = []

for i in range(5):
    num = float(input('Digite um numero:'))
    lista.append(num)

print(somarlista(lista))
