notas = []
for cont in range(1,5):
    nota = float(input(f'Informe a {cont}ª nota: '))
    notas.append(nota)
soma = sum(notas)
media = soma / len(notas)
print(f'Notas cadastradas: {notas}')
print(f'Média final do aluno: {media:.1f}')
