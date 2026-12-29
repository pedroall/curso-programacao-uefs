from math import sqrt

def somar(a, b):
    print(a + b)

def subtrair(a, b):
    print(a - b)

def multiplicar(a, b):
    print(a * b)

def dividir(a, b):
    try:
        print(a / b)
    except ZeroDivisionError:
        print('Divisão por zero não é possível!')
def potenciacao(a, b):
    print(a ** b)
def raiz(a):
    if a >= 0:
        print(sqrt(a))
    else:
        print('Não é possivel calcular raiz de numeros negativos!')

opcao = 0
while True:
    print('====== CALCULADORA ======')
    print('1 - Somar')
    print('2 - Subtrair')
    print('3 - Multiplicar')
    print('4 - Dividir')
    print('5 - Potenciação')
    print('6 - Raiz quadrada')

    opcao = input("Escolha uma opção: ")
    try:
        a = int(input('Digite um numero: '))

        b = 2
        if opcao != "6":
            b = int(input('Digite um número: '))
        if opcao == "1":
            somar(a,b)
        if opcao == "2":
            subtrair(a,b)
        if opcao == "3":
            multiplicar(a,b)
        if opcao == "4":
            dividir(a,b)
        if opcao == "5":
            potenciacao(a,b)
        if opcao == "6":
            raiz(a)

    except ValueError:
        print('Digite um número!')

