# Um processo seletivo exige que o candidato tenha entre 21 e 35 anos de idade. Crie um programa em Python que leia a idade e valide essa faixa etária usando uma única condição composta.

idade = int(input("Idade: "))
if idade >= 21 and idade <= 35:
    print("Idade Válida!")
else:
    print("Idade Inválida!")