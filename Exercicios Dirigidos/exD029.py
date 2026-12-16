# Escreva um algoritmo que utilize o laço for para percorrer todos os números inteiros de 1 a 100. O programa deve somar apenas os números que forem múltiplos de 3 e, ao final do programa, exibir o resultado da soma total acumulada.
soma = 0
for i in range(1,101):
    if i % 3 == 0:
        soma += i
print(soma)