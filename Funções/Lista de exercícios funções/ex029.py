def fibonacci(pos):
    if pos == 1:
        return 0
    elif pos == 2 or pos == 3:
        return 1
    else:
        return fibonacci(pos - 2) + fibonacci(pos - 1)
num = int(input('Informe a posição de fibonacci que quer descubrir:  '))
print(f'A {num}ª posição de fibonacci é {fibonacci(num)}')
