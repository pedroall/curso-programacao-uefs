def calcular_media(nota1, nota2, nota3):
    soma = nota1 + nota2 + nota3
    media = soma / 3
    return media

numero1 = int(input('Numero 1:'))
numero2 = int(input('Numero 2:'))
numero3 = int(input('Numero 3:'))

media = calcular_media(numero1, numero2, numero3)

print(media)
