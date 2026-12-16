#Crie um programa que leia três notas de um aluno, calcule a média aritmética e verifique o status:
#se a média for maior ou igual a 7.0, exiba "Aprovado"; caso contrário, exiba "Recuperação".
n1 = float(input("Informe a primeira nota: "))
n2 = float(input("Informe a segunda nota: "))
n3 = float(input("Informe a terceira nota: "))
media = (n1 + n2 + n3)/3
if media >= 7:
    print("Aprovado")
else:
    print("Recuperação")