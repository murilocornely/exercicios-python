#Faça um algoritmo que receba dois números inteiros. O programa deve comparar ambos e exibir qual deles é o maior.
#Se forem iguais, deve exibir a mensagem: "Os números são iguais".
n1 = int(input("Diga o primeiro número inteiro: "))
n2 = int(input("Diga o segundo número inteiro: "))
if n1 > n2:
    print(f"O {n1} é o maior número")
elif n1 == n2:
    print("Os números são iguais")
else:
    print(f"O {n2} é o maior número")