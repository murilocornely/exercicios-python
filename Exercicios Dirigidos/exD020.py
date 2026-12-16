# Crie um sistema simples que armazene uma usuario_correto e uma senha_correta. Peça para o usuário digitar o login e a senha. Exiba "Autenticação bem-sucedida" apenas se ambos estiverem corretos; caso contrário, exiba "Dados inválidos".

usuario_correto = "murilo"
senha_correta = "123"
print("----- Login -----")
resposta_usuario = str(input("Informe o usuário: "))
resposta_senha = str(input("Informe a senha: "))
if resposta_usuario == usuario_correto and resposta_senha == senha_correta:
    print("Autenticação bem-sucedida")
else:
    print("Dados inválidos")