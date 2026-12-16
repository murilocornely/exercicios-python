dados = [22, -1, 25, -1, -1, 28, 30]
for posicao, dado in enumerate(dados):
    if dado == -1:
        dados[posicao] = 0
print(f'Lista final: {dados}')
