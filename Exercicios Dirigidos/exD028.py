# Desenvolva um programa que solicite um número inteiro ao usuário. Utilizando a estrutura for combinada com a função range(), calcule e exiba a tabuada desse número de 1 a 10.
num = int(input("Diga um número inteiro: "))
for tabuada in range(1, 11):
    print(num, "x", tabuada, "=", num*tabuada)