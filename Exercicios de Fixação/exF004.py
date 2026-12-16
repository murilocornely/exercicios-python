#Crie um script que solicite o nome de um produto e o seu preço.
#No final, exiba a mensagem: "O produto [Nome] custa R$ [Preço]".
nome_produto = str(input("Informe o nome do produto: "))
preco_produto = float(input("Informe o valor do produto: R$"))
print(f"O produto {nome_produto} custa R${preco_produto}.")