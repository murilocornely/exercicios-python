#Crie um programa que funcione como uma tela de login simples. O sistema deve pedir para o usuário digitar uma senha. 
#Enquanto a senha digitada não for "acesso123", o programa deve exibir a mensagem "Senha Incorreta! Tente novamente.
#" e pedir a senha outra vez. Quando ele acertar, exiba: "Bem-vindo ao sistema!".

senha = "acesso123"
while True:
    usuario = str(input("Informe a senha: "))
    if usuario != senha:
        print("Senha Incorreta! Tente novamente")
    else:
        break
print("Bem-vindo ao sistema!")
