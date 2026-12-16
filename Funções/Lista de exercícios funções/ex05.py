def calcular_retangulo(base, altura):
    return base * altura
base_retangulo = float(input('Informe a base do retângulo(M²): '))
altura_retangulo = float(input('Informe a altura do retângulo(M²): '))
print(f'A área do retângulo é de {calcular_retangulo(base_retangulo, altura_retangulo):.2f}M²')
