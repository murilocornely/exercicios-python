def validacao_triangulo(a, b, c):
    if a < b + c and b < a + c and c < a + b:
        if a == b and b == c and c == a:
            return 'equilátero'
        elif a != b and b != c and c != a:
            return 'escaleno'
        else:
            return 'isóceles'
    else:
        return 'não é um triângulo'
l1 = float(input('Informe o primeiro lado do triângulo: '))
l2 = float(input('Informe o segundo lado do triângulo: '))
l3 = float(input('Informe o terceiro lado do triângulo: '))
print(f'As medidas formam um triângulo {validacao_triangulo(l1, l2, l3)}')
