# O departamento de RH de uma empresa quer avaliar a satisfação dos funcionários em **2 departamentos** diferentes. 
# Em cada departamento, serão entrevistados **3 colaboradores**. Cada colaborador deve dar uma nota de satisfação de 1 a 5 para a empresa.
# O programa deve processar as respostas uma a uma e exibir a percepção do funcionário:

# - Nota **1 ou 2**: "Colaborador Insatisfeito (Risco de Turnover)"
# - Nota **3**: "Colaborador Neutro"
# - Nota **4 ou 5**: "Colaborador Satisfeito (Engajado)"
for departamento in range(1,3):
    print(f"{f' {departamento}° Departamento ':-^25}")
    for colaboradores in range(1,4):
        print(f"{f' {colaboradores}° Colaborador ':-^20}")
        nota_de_satisfacao = int(input("Qual a nota(1 a 5) de satisfação do colaborador? "))
        if nota_de_satisfacao == 1 or nota_de_satisfacao == 2:
            print("Colaborador Insatisfeito (Risco de Turnover)")
        elif nota_de_satisfacao == 3:
            print("Colaborador Neutro")
        elif nota_de_satisfacao == 4 or nota_de_satisfacao == 5:
            print("Colaborador Satisfeito (Engajado)")
        else:
            print("Nota Inválida!")
