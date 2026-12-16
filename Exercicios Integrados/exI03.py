membros = []
tarefas = []
def mostrar_menu(): #MENU
    print(f'''{'-'*12} Menu {'-'*12}
1. Adicionar Membro e Tarefa
2. Listar Equipe e Progresso
3. Encerrar Sistema
{'-='*15}''')
def validar_nome(nome):
    nome = nome.strip()
while True:
    mostrar_menu()
    opcao_do_usuario = str(input('Informe a opção desejada: ')).strip()
    if opcao_do_usuario == "1":
        membro = str(input('Informe o nome do membro: '))
        validar_nome(membro)
    elif opcao_do_usuario == "2":
        print('Área em desenvolvimento')
    elif opcao_do_usuario == "3":
        break
    else:
        print('Opção inválida. Tente Novamente!')
