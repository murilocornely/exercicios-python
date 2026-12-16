# Elabore um algoritmo que receba o salário de um cliente, o valor da parcela solicitada e o tempo de serviço em meses.
# O empréstimo só é aprovado se o valor da parcela for menor que 30% do salário E o tempo de serviço for maior que 12 meses.

salario = float(input("Informe o salário do cliente: R$"))
valor_da_parcela = float(input("Informe o valor da parcela: R$"))
tempo = int(input("Informe em quantos meses será a parcela: "))
if valor_da_parcela < salario * 0.30 and tempo > 12:
    print("Empréstimo Aprovado!")
else:
    print("Empréstivo Negado!")