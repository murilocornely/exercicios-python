#Escreva um script que leia um número inteiro.
#Utilizando o operador de resto (%), verifique e exiba se o número digitado é Par ou Ímpar.
num = int(input("Informe um número inteiro: "))
if num % 2 == 0:
    print("O número é par.")
else:
    print("O número é ímpar.")