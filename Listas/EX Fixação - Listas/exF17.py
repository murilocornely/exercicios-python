numeros = [10, 20, 30, 40, 50]
tamanho = len(numeros)
for i in range(tamanho // 2):
    inversor = tamanho - 1 - i
    numeros[i], numeros[inversor] = numeros[inversor], numeros[i]
print(f'Lista invertida: {numeros}')
