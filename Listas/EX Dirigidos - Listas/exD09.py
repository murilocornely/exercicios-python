numeros = [10, 20, 30, 40, 50]
tamanho = len(numeros)
for n in range(tamanho // 2):
    inversor = tamanho  - 1 - n
    numeros[n], numeros[inversor] = numeros[inversor], numeros[n]
print(f'Lista invertida: {numeros}')
