palestrantes = ['Toguro', 'Bruno', 'Renato', 'Julio', 'Pablo']
nome = str(input('Informe o nome do palestrante: ')).title().strip()
if nome in palestrantes:
    print('Acesso Autorizado!')
else:
    print('Nome não encontrado na lista.')
