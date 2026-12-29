def verificar_numero(n):
    if n > 0:
        return 'Positivo'
    if n < 0:
        return 'Negativo'
    if n == 0:
        return 'Zero'

numero = int(input('Numero: '))
print(verificar_numero(numero))

