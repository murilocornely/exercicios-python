quilometros_diarios = [5.2, 8.0, 4.1, 10.5, 7.3]
maior = quilometros_diarios[0]
for km in quilometros_diarios:
    if km > maior:
        maior = km
print(f'A maior distância percorrida foi de {maior}km')
