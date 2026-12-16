# Peça para o usuário digitar um número inteiro positivo.
# Utilizando o laço `while`, crie uma contagem regressiva que vá desse número digitado até 0, exibindo cada valor na tela.
num = int(input("Informe um número inteiro positivo: "))
while num != -1:
    print(num)
    num -= 1