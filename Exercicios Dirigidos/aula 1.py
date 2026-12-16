print("Olá mundo!")

menu = """
======== Menu de Opções ========
1. Cadastrar Cliente
2. Buscar Relatório
3. Sair do Sistema
================================
"""
print(menu)
escolha_usuario = int(input("Informe a sua opção: "))

if escolha_usuario == 1:
    print("========== Informe os Dados do usuário ==========")
    nome_cliente = str(input("Nome: "))
    idade_cliente = int("Idade: ")
    senha_cliente = int(input("Senha: "))
elif escolha_usuario == 2:
    print("=========== Relatório ===========")
    

