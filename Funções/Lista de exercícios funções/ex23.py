def matriz(numero):
    for i in range(1, numero + 1):
        for ii in range(1, numero + 1):
            if i == ii:
                print("\033[32m1", end="\033[m")
            else:
                print("0", end="")
        print(end="\n")
num = int(input("Informe um numero inteiro: "))
matriz(num)
