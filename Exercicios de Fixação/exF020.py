#**20. Radar de Velocidade Inteligente (Cenário: Trânsito/Mobilidade)**

# Um radar de trânsito em uma avenida precisa aplicar multas proporcionais à velocidade do motorista. 
#A velocidade máxima permitida no local é de **80 km/h**. 
#Escreva um algoritmo que leia a velocidade de um carro e exiba uma mensagem baseada nos seguintes critérios:

# - Se a velocidade for **igual ou menor que 80 km/h**: exiba "Velocidade Permitida".
# - Se for **maior que 80 km/h e até 100 km/h**: exiba "Multa Leve: Infração por ultrapassar o limite em até 20%".
# - Se for **maior que 100 km/h**: exiba "Multa Gravíssima: Infração por ultrapassar o limite em mais de 20%!".

velocidade = float(input("Informe a velocidade do carro(Km/h): "))
if velocidade <= 80:
    print("Velocidade Permitida")
elif velocidade > 80 and velocidade <= 100:
    print("Multa Leve: Infração por ultrapassar o limite em até 20%")
elif velocidade > 100:
    print("Multa Gravíssima: Infração por ultrapassar o limite em mais de 20%!")
    