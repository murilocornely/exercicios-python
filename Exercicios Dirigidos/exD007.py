# Escreva um algoritmo que receba o código de um produto (número inteiro) e a extensão do arquivo (ex: ".png"). O programa deve juntar ambos em uma única variável e exibir o nome final do arquivo na tela.

codigo = int(input("Informe o código do produto: "))
extensao = str(input("Informe a extensão do arquivo: "))
arquivo_final = str(codigo) + extensao
print("Nome final do arquivo:", arquivo_final)
