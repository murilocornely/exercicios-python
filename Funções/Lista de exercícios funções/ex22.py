def piramide(numero):
    for c in range(1, numero + 1):
        print('*'*c)
num = int(input("Informe a altura da pirâmide: "))
piramide(num)
