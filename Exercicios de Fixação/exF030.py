#Uma criança decidiu guardar dinheiro em um cofrinho durante 7 dias. 
#No primeiro dia, ela guarda R$ 2,00. 
#A cada dia que passa, ela guarda R$ 2,00 a mais que no dia anterior (Dia 1: R$2, Dia 2: R$4, Dia 3: R$6...). 
#Escreva um programa usando for que calcule e exiba o valor total acumulado no cofrinho ao final do 7º dia.
cofrinho = 0
soma = 0
for i in range(1,8):
    cofrinho += 2
    soma += cofrinho
    print(f"Dia {i}: R${cofrinho}")
print(f"O total acumulado durante os 7 dias é de R${soma}")
