# Crie um programa que solicite a idade de um usuário e se ele possui documento de identidade ("sim" ou "nao").
# O programa deve exibir "Acesso Permitido" se a idade for maior ou igual a 18 E possuir documento.

idade = int(input("Informe sua idade: "))
possui_documento = str(input("Você possui documento de identidade? [S/N]: ")).lower().strip()
if idade >= 18 and possui_documento == "s":
    print("Acesso Permitido!")
else:
    print("Acesso Negado!")