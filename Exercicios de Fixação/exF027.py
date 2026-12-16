#Escreva um programa que simule a contagem regressiva para o lançamento de um foguete.
# O programa deve exibir na tela os números de 10 até 1 de forma decrescente e, no final, mostrar a palavra "Decolar!".
from time import sleep
for i in range(10, 0 , -1):
    print(i)
    sleep(1)
print("Decolagem!")