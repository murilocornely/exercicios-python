# Um hotel sustentável quer auditar o desperdício de água. O prédio possui **3 andares**, e cada andar tem **2 quartos**.
# O auditor passará de andar em andar medindo o consumo diário de água (em litros) de cada quarto. 
# Crie um script que receba esses dados e utilize o `elif` para classificar o consumo de cada quarto:

# - Consumo **menor que 100 litros**: "Consumo Eficiente 🌱"
# - Consumo **entre 100 e 250 litros**: "Consumo Normal"
# - Consumo **maior que 250 e até 400 litros**: "Consumo Excessivo ⚠️"
# - Consumo **acima de 400 litros**: "ALERTA: Possível Vazamento! 🚨"
for andar in range(1,4):
    print(f"{f' {andar}° Andar ':-^25}")
    for quarto in range(1,3):
        print(f"{f' {quarto}° Quarto ':-^20}")
        consumo_de_agua = float(input("Informe o consumo de água(L): "))
        if consumo_de_agua < 100:
            print("Consumo Eficiente 🌱")
        elif consumo_de_agua <= 250:
            print("Consumo Normal")
        elif consumo_de_agua <= 400:
            print("Consumo Excessivo ⚠️")
        else:
            print("ALERTA: Possível Vazamento! 🚨")
