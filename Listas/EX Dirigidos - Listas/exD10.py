numeros = [7, 2, 5, 1, 9]
n = len(numeros)
for i in range(n):
    for j in range(0, n - 1 - i):
        if numeros[j] > numeros[j + 1]:
            numeros[j], numeros[j + 1] = numeros[j + 1], numeros[j]
print(f'Lista ordenada: {numeros}')
        