emails = ["ana@test.com", "joao@test.com", "ana@test.com", "luis@test.com", "joao@test.com"]
nova_lista = []
for email in emails:
    if email not in nova_lista:
        nova_lista.append(email)
print(f'Lista sem repetição: {nova_lista}')
