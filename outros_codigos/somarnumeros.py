def somar_numeros(numero):
    soma = 0
    for i in range(1, numero + 1):
        soma += i
    return soma

print(somar_numeros(6))
