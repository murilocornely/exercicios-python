#Elabore um programa que calcule automaticamente a soma de todos os números pares que existem no intervalo entre 1 e 50. 
#Ao final, o programa deve exibir apenas o valor total acumulado da soma.
soma = 0
for cont in range(1, 51):
    if cont % 2 == 0:
        soma += cont
print(soma)