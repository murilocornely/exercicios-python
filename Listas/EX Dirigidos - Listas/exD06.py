pares = []
impares = []
numeros = []
for cont in range(1,7):
    num = float(input(f'Informe o {cont}º número qualquer: '))
    numeros.append(num)
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)
print(f'Os números informados são: {numeros}')
print(f'Os números pares informados são: {pares}')
print(f'Os números impares informados são: {impares}')
