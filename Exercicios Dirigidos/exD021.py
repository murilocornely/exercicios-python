# **Simulador de Alíquota de Imposto (Cenário: Finanças Pessoais)**

# **Enunciado:** Crie um programa que receba o salário bruto mensal de um funcionário e 
#calcule o valor a ser retido para o imposto de renda simplificado, baseando-se nas seguintes faixas:

# - Salário **até R$ 2.000,00**: Isento (0% de imposto).
# - Salário **de R$ 2.000,01 até R$ 4.000,00**: Alíquota de **7.5%**.
# - Salário **de R$ 4.000,01 até R$ 6.000,00**: Alíquota de **15%**.
# - Salário **acima de R$ 6.000,00**: Alíquota de **22.5%**.

# O programa deve exibir na tela a alíquota aplicada e o valor exato em reais que será descontado.
sal_bruto = float(input("Informe o salário bruto mensal: R$"))
if sal_bruto <= 2000:
    aliquota = 0
    desconto = 0
elif sal_bruto > 2000 and sal_bruto <= 4000:
    aliquota = 7.5
    desconto = sal_bruto * 0.075
elif sal_bruto > 4000 and sal_bruto <= 6000:
    aliquota = 15
    desconto = sal_bruto * 0.15
else:
    aliquota = 22.5
    desconto = sal_bruto * 0.0225
print(f"A aliquota é de {aliquota}%. Com um total a pagar de R${desconto}")
