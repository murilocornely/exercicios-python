# Elabore um programa que receba duas notas de um aluno. Calcule a média ponderada sabendo que a primeira nota tem peso 3 e a segunda nota tem peso 7.

n1 = float(input("Informe a primeira nota: "))
n2 = float(input("Informe a segunda nota: "))
n1 *= 3
n2 *= 7
media = (n1 + n2) / 10
print("A média ponderada é", media)