def classificador_de_media(media): #Status do aluno
    if media >= 7:
        return '\033[32mAprovado\033[m'
    elif media >= 5:
        return '\033[33mRecuperação\033[m'
    else:
        return '\033[31mReprovado\033[m'
soma_nota = 0
for contador in range(1,4): # Informar as notas
    nota = float(input(f'Informe a {contador}ª nota: '))
    soma_nota += nota
media_nota = soma_nota / 3 # Calcular a média
status_do_aluno = classificador_de_media(media_nota)
print(f'Status do aluno: {status_do_aluno}')
