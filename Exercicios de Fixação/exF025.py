#Um cliente comprou um produto no valor de R$ 1.000,00 e decidiu pagar em 5 parcelas mensais fixas. 
#Escreva um programa utilizando o laço for que exiba na tela o cronograma de pagamento, mostrando linha por linha: 
#"Parcela 1: R$ 200.00", "Parcela 2: R$ 200.00", até a quinta parcela.
valor = float(input("Informe o valor do produto: "))
parcelas = int(input("Vai pagar em quantas parcelas? "))
valor_das_parcelas = valor / parcelas
for parcela in range(1,parcelas + 1):
    print(f"Parcela {parcela}: R${valor_das_parcelas}")
