alunos = ['Carlos', 'Beatriz', 'Lucas', 'Mariana', 'Rafael', 'Juliana', 'Fernando']
nome_do_aluno = str(input('Nome do aluno: ')).title().strip()
encontrado = False
for pos, nome in enumerate(alunos):
    if nome == nome_do_aluno:
        print(f'Aluno encontrado na posição {pos}.')
        encontrado = True
        break
if not encontrado:
    print('Aluno não cadastrado')
