# Crie um programa que utilize um laço while para exibir na tela uma contagem regressiva de 10 até 1. O laço deve parar assim que atingir o número 0 e exibir a palavra "Decolagem!".
from time import sleep
cont = 10
while cont >= 0:
    print(cont)
    sleep(1)
    cont -= 1
print("Decolagem!")