acoes = [45.20, 48.00, 44.10, 49.50, 46.00]
menor = acoes[0]
maior = acoes[0]
for acao in acoes:
    if acao < menor:
        menor = acao
    if acao > maior:
        maior = acao
print(f'A lista de valores informados: {acoes}')
print(f'O menor valor presente na lista é R${menor:.2f}')
print(f'O maior valor presente na lista é R${maior:.2f}')
