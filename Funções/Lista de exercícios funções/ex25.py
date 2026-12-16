def caixa_eletronico(saque):
    nota_de_50 = 0
    nota_de_20 = 0
    nota_de_10 = 0
    nota_de_1 = 0
    while True:
        if saque % 50 == 0:
            saque -= 50
            nota_de_50 += 1
        elif saque % 20 == 0:
            saque -= 20
            nota_de_20 += 1
        elif saque % 10 == 0:
            saque -= 10
            nota_de_10 += 1
        elif saque % 1 == 0:
            saque -= 1
            nota_de_1 += 1
        if saque == 0:
            break
    print(f"""
Notas de 50: {nota_de_50}
Notas de 20: {nota_de_20}
Notas de 10: {nota_de_10}
Notas de 1: {nota_de_1}
""")
valor_do_saque = int(input("Informe o valor do saque: "))
caixa_eletronico(valor_do_saque)
