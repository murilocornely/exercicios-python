notas = []
for i in range(1,6):
    notas.append(float(input(f'Informe a {i}ª nota: ')))
media = sum(notas) / len(notas)
print(f'A média da turma é de {media:.2f} pontos.')
