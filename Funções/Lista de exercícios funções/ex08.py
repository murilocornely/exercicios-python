def maior_numero(n1, n2):
    if n1 > n2:
        return n1
    else:
        return n2
a = int(input('Informe o valor de A: '))
b = int(input('Informe o valor de B: '))
maior = maior_numero(a, b)
print(f'O maior número entre {a} e {b} é o {maior}')
