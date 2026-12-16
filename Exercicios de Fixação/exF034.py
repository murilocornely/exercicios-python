#**Contexto:** Uma empresa distribuidora quer analisar o desempenho de suas vendas em 3 regiões diferentes do país (Sul, Sudeste e Nordeste). 
#Para cada uma dessas 3 regiões, o gerente precisa cadastrar o valor das vendas de **2 produtos** principais.

# **O Desafio:** Escreva um programa em Python que utilize um laço de repetição externo para passar por cada uma das 3 regiões. 
#Dentro de cada região, utilize um laço interno para pedir o valor de venda dos 2 produtos. 
#Conforme os valores forem digitados, use a estrutura `if/elif/else` 
#para classificar o desempenho de cada produto individualmente na tela segundo os critérios:

# - Valor **menor que R$ 5.000,00**: Exiba `"Desempenho: Crítico"`
# - Valor **entre R$ 5.000,00 e R$ 15.000,00**: Exiba `"Desempenho: Dentro da Média"`
# - Valor **maior que R$ 15.000,00**: Exiba `"Desempenho: Excelente!"`

# O programa também deve exibir claramente na tela quando estiver mudando de região para que o usuário não se confunda no terminal.
regioes = "Sul", "Sudeste", "Nordeste"
for i in range(0,3):
    print(f" {f' Região {regioes[i]} ':=^30} ")
    for produtos in range(1,3):
        valor_de_venda = float(input(f"Informe o valor de venda do {produtos}° produto: R$"))
        if valor_de_venda < 5000:
            print("Desempenho: Crítico")
        elif valor_de_venda >= 5000 and valor_de_venda <= 15000:
            print("Desempenho: Dentro da Média")
        else:
            print("Desempenho: Excelente!")
print("=-"*25)