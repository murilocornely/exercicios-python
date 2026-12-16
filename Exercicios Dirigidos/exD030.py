# Uma empresa de transportes monitora uma frota de **2 caminhões**. Cada caminhão realiza **3 entregas** no dia.
# Escreva um programa que passe por cada caminhão e, para cada entrega realizada, peça o peso da carga (em toneladas).
# O programa deve classificar o tipo de desgaste mecânico gerado por aquela entrega com base nas regras:

# - Peso **até 2 toneladas**: "Desgaste Baixo (Rodagem Leve)"
# - Peso **maior que 2 e até 7 toneladas**: "Desgaste Moderado (Rodagem Padrão)"
# - Peso **maior que 7 toneladas**: "Desgaste Alto (Exige Manutenção Preventiva!)"
for caminhao in range(1,3):
    print(f"{f' Caminhão {caminhao} ':-^25}")
    for entrega in range(1,4):
        print(f"{f' Dados da {entrega}ª Entrega ':-^25}")
        peso = float(input("Peso(t): "))
        if peso <= 2:
            print("Status: Desgaste Baixo (Rodagem Leve)")
        elif peso <= 7:
            print("Status: Desgaste Moderado (Rodagem Padrão)")
        else:
            print("Status: Desgaste Alto (Exige Manutenção Preventiva!)")
print("=-"*30)
