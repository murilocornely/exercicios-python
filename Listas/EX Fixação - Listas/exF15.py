pares = []
impares = []
for i in range(1,7):
    num = int(input(f'Informe o {i}º número inteiro: '))
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)
print(f'Os números pares informados são: {pares}')
print(f'Os números ímpares informados são: {impares}')
