def saudacao(nome):
    print(f'Olá {nome}! Seja bem-vindo(a) ao ambiente Python.')
nome_usuario = str(input('Qual o seu nome? ')).title().strip()
saudacao(nome_usuario)
