def media_do_aluno(nota1, nota2, nota3):
    return (nota1 + nota2 + nota3) / 3
n1 = float(input('1ª nota: '))
n2 = float(input('2ª nota: '))
n3 = float(input('3ª nota: '))
print(f'A média do aluno é {media_do_aluno(n1, n2, n3):.2f}')
