temperaturas = [12, -3, 5, 0, -1, -8, 10]
negativas = []
for temp in temperaturas:
    if temp < 0:
        negativas.append(temp)
print(f'As temperaturas informadas: {temperaturas}')
print(f'As temperaturas negativas são: {negativas}')
