# Escreva um script em Python que leia o preço original de um produto (número real/float) e aplique um desconto padrão de 12%. Exiba o valor do desconto e o preço final a ser pago.

valor_do_produto = float(input("Qual o valor do produto? R$"))
desconto = (valor_do_produto * 0.12)
valor_final = valor_do_produto - desconto
print("O desconto é de R$",desconto,"com um valor final de R$",valor_final,"a ser pago.")