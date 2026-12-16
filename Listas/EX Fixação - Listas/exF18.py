produtos = ["Parafuso", "Prego", "Martelo", "Alicate"]
produto_desejado = str(input('Informe o produto desejado: ')).title().strip()
for pos, nome in enumerate(produtos):
    if nome == produto_desejado:
        msg = (f'Produto disponível na prateleira: {pos}')
        break
    else:
        msg = ('Produto esgotado!')
print(msg)
