# Escreva um algoritmo que avalie a segurança de um reator industrial. Se a temperatura for maior que 100°C OU a pressão for maior que 50 atm, exiba: "ALERTA: Ativar resfriamento de emergência!".

print("----- Avaliação de Segurança do Reator -----")
temperatura = float(input("Informe a temperatura(°C): "))
pressao = int(input("Informe a pressão de atm: "))
if temperatura > 100 or pressao > 50:
    print("ALERTA: Ativar resfriamento de emergência!")