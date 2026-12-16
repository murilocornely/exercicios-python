# lista_de_convidados = ["Ana", "Bruno", "Carlos" ]
# lista_de_convidados.append("Diana")
# lista_de_convidados.remove("Bruno")
# print(f'Lista final de convidados: {lista_de_convidados}')

convidados = ["Ana", "Bruno", "Carlos" ]
convidados.append("Diana")
convidados.remove("Bruno")
print(f'Lista final de convidados: {convidados}')
for c in range(0, len(convidados)):
    print(f'{c + 1}. {convidados[c]}')
