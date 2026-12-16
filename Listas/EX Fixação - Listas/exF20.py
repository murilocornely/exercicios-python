pontos = [88, 12, 45, 5, 67]
tamanho = len(pontos)
for i in range(tamanho):
    for j in range(0, tamanho - 1 - i):
        if pontos[j] > pontos[j + 1]:
            pontos[j], pontos[j + 1] = pontos[j + 1], pontos[j]
print(f'Lista ordenada: {pontos}')
 