#Escreva um algoritmo que pergunte ao professor quantos alunos existem na sala de aula. 
#Em seguida, utilizando um laço de repetição, o programa deve pedir para o professor digitar a nota de cada um desses alunos. 
#No final, calcule e exiba a média geral da turma (Soma de todas as notas dividida pela quantidade de alunos).
soma = 0
quantidade_de_alunos = int(input("Quantos alunos tem na sala de aula? "))
print("Agora diga a nota de cada aluno:")
for i in range(1,quantidade_de_alunos + 1):
    nota = float(input(f"{i}° aluno: "))
    soma += nota
media = soma / quantidade_de_alunos
print(f"A média das notas é {media:.2f}")