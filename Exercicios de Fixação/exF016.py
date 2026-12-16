#Desenvolva um sistema que peça a idade de uma pessoa e pergunte se ela possui título de eleitor (responda com "sim" ou "nao").
#O programa deve exibir "Voto Obrigatório" apenas se a pessoa tiver entre 18 e 70 anos E possuir o título.
idade = int(input("Informe sua idade: "))
titulo_eleitor = str(input("Você tem título de eleitor? [S/N]: ")).lower().strip()
if idade >= 18 and idade <= 70 and titulo_eleitor == "s":
    print("Voto Obrigatório")
else:
    print("Voto não Obrigatório")