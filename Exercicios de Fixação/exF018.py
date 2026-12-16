#18. O Classificador de Descontos (Cenário: E-commerce)

# Uma loja de roupas criou uma campanha onde o desconto depende do valor total das compras do cliente. 
#Escreva um programa que receba o valor total da compra e aplique as seguintes regras:

# - Se o valor for **menor que R$ 100,00**, o cliente não ganha desconto.
# - Se o valor for **entre R$ 100,00 e R$ 299,99**, ele ganha **10% de desconto**.
# - Se o valor for **de R$ 300,00 para cima**, ele ganha **20% de desconto**.
# O programa deve calcular o valor do desconto e exibir na tela o preço final que o cliente irá pagar.
compra = float(input("Informe o valor da compra: "))
if compra < 100:
    print(f"O valor final da compra é de R${compra:.2f}")
elif compra >= 100 and compra < 300:
    print(f"O valor final é de R${compra - (compra * 0.10):.2f}")
elif compra >= 300:
    print(f"O valor final é de R${compra - (compra * 0.20):.2f}")
