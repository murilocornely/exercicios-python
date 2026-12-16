#Escreva um algoritmo que solicite um número inteiro qualquer ao usuário. 
#Utilizando a estrutura for e a função range(), exiba a tabuada completa desse número (de 1 a 10) no formato clássico:
#  X x número = Resultado.
num = int(input("Informe um número inteiro: "))
for tabuada in range(1, 11):
    print(f"{num} x {tabuada} = {tabuada * num}")
