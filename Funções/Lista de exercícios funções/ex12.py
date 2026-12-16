def validacao_triangulo(a, b, c):
    if a < b + c and b < a + c and c < b + a:
        return 'SIM'
    else:
        return 'NÃO'
l1 = float(input('Informe o primeiro lado do triângulo: '))
l2 = float(input('Informe o segundo lado do triângulo: '))
l3 = float(input('Informe o terceiro lado do triângulo: '))
print(f'As medidas formam um triângulo? {validacao_triangulo(l1, l2, l3)}')
