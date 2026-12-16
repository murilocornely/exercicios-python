#Escreva um script que peça um número ao usuário e verifique se ele é positivo, negativo ou igual a zero,
#exibindo a respectiva mensagem na tela.
num = int(input("Informe um número: "))
if num > 0:
    print("O número é positivo")
elif num < 0:
    print("O número é negativo")
else:
    print("O número é nulo")
    