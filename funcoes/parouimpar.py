def parouimpar(n):
    if (n % 2) == 0:
        return 'Par'
    else:
        return 'Impar'

numero = int(input('Numero: '))

resultado = parouimpar(numero)
print(resultado)
