#**19. Diagnóstico de IMC Simplificado (Cenário: Saúde/Bem-estar)**

#O Índice de Massa Corporal (IMC) é calculado dividindo o peso pela altura ao quadrado. 
#Crie um script que receba o **peso** (em kg) e a **altura** (em metros) de uma pessoa,
#calcule o seu IMC e exiba a sua classificação de acordo com a tabela abaixo:

# - IMC **menor que 18.5**: "Abaixo do peso"
# - IMC **entre 18.5 e 24.9**: "Peso normal"
# - IMC **entre 25.0 e 29.9**: "Sobrepeso"
# - IMC **de 30.0 para cima**: "Obesidade"

peso = float(input("Informe seu peso(Kg): "))
altura = float(input("Informe sua altura(m): "))
imc = peso / altura** 2
if imc < 18.5:
    print("Abaixo do peso")
elif imc >= 18.5 and imc < 25:
    print("Peso normal")
elif imc >= 25 and imc < 30:
    print("Sobrepeso")
elif imc > 30:
    print("Obesidade")