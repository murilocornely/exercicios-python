# Desenvolva um programa que peça dois números inteiros ao usuário. O programa deve calcular e exibir o quociente inteiro da divisão e, em outra linha, o resto da divisão (%).

n1 = float(input("Diga o valor do primeiro número: "))
n2 = float(input("Diga o valor do segundo número: "))

quociente = n1 // n2
resto_divisao = n1 % n2
print("O quociente dos números", n1, "//", n2,"é", quociente)
print("E o resto da divisão é", resto_divisao)
