def calcular_preco_desconto(preco_original, porcentagem_desconto):
    return preco_original - (preco_original * (porcentagem_desconto/100)) 
preco_do_produto = float(input('Informe o valor do produto: '))
desconto = int(input('Informe o valor do desconto: '))
preco_com_desconto = calcular_preco_desconto(preco_do_produto, desconto)
print(f'O valor com o desconto aplicado é R${preco_com_desconto:.2f}')
