# Escreva um programa que leia dois valores para as variáveis A e B. Em seguida, faça o programa trocar os valores entre elas (o que estava em A vai para B e vice-versa) e exiba os novos valores na tela.

a = input("Defina o valor de A: ")
b = input("Defina o valor de B: ")

c = a
a = b
b = c

print("O novo valor de A é", a, ". E o de B é", b)
