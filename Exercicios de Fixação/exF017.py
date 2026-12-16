#Faça um programa que receba três valores reais correspondentes aos lados de um triângulo.
#O script deve verificar e classificar o triângulo como:

# - **Equilátero:** todos os lados iguais;
# - **Isósceles:** dois lados iguais;
# - **Escaleno:** todos os lados diferentes.
v1 = int(input("Informe o primeiro valor: "))
v2 = int(input("Informe o segundo valor: "))
v3 = int(input("Informe o terceiro valor: ")) 
if v1 == v2 == v3:
    print("O triângulo é Equilátero")
elif v1 == v2 != v3 or v2 == v3 != v1 or v1 == v3 != v2:
    print("O triângulo é Isósceles")
else:
    print("O triângulo é Escaleno")