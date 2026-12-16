#Crie um script que receba um número inteiro digitado pelo usuário (por exemplo, 8). 
#O programa deve utilizar um laço de repetição para exibir na tela uma linha horizontal composta por aquela quantidade de caracteres asteriscos *. 
#Se o usuário digitar 5, a saída deve ser *****. Se digitar 3, a saída deve ser ***.
num = int(input("Informe um número inteiro: "))
for i in range(1, num + 1):
    print("*", end="")
