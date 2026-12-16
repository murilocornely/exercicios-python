# Crie um script que receba o status do convite de uma pessoa (True ou False) e se ela está na lista de convidados especiais (True ou False). Permita a entrada se qualquer uma das condições for verdadeira.

convite = str(input("Você foi convidado pra festa? [S/N]: ")).lower().strip()
convidados_especiais = str(input("Você está na lista de convidados especiais? [S/N]: ")).lower().strip()
acesso = False
if convite == "s" or convidados_especiais == "s":
    acesso = True
if acesso:
    print("Entrada permitida!")
else:
    print("Entrada Negada!")