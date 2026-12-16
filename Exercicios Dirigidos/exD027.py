# Escreva um algoritmo que peça continuamente para o usuário digitar uma senha. O laço while deve continuar repetindo a pergunta por tempo indeterminado e só deve encerrar quando o usuário finalmente digitar a senha correta "python123".
resposta = ""
while resposta != "python123":
    resposta = str(input("Informe a senha: "))
print("Senha correta!")