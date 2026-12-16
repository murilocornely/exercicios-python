def calculadora(n1, n2, operador):
    if operador == '+':
        return n1 + n2
    elif operador == '-':
        return n1 - n2
    elif operador == '/':
        return n1 / n2
    else:
        return '\033[31mERRO! OPERADOR INVÁLIDO\033[m'
while True:
    print(' Calculadora '.center(30,'='))
    v1 = float(input('Primeiro valor: '))
    operador = str(input('Operador: '))
    v2 = float(input('Segundo valor: '))
    resultado = calculadora(v1, v2, operador)
    print(f'Resultado: {resultado}')
    validador = ''
    while validador != 'N' and validador != 'S':
        validador = str(input('Você quer calcular mais? [S/N]: ')).upper().strip()
    if validador == 'N':
        break
print(' ACABOU '.center(20, '-'))
