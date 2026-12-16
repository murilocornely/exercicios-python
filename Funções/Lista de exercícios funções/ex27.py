def contagem(n):
    print(n)
    if n == 0:
        print("Fogo!")
    else:
        contagem(n - 1)
numero = int(input("Digite um número inteiro positivo: "))
contagem(numero)