from time import sleep
#Listas das estatísticas gerais
alunos = []
medias = []
frequencias = []
#Cores
reset = "\033[m"
azul = "\033[34m"
vermelho = "\033[31m"
verde = "\033[32m"
#Mensagem de ERRO
erro_de_digitacao = f'{vermelho}Erro! Verifique sua resposta e tente novamente {reset}'
def mostrar_menu():
    print(f"""{'~-'*8} Menu {'~-'*8}
1. Cadastrar Aluno
2. Listar Diário de Classe
3. Exibir Estatísticas da Turma
4. Sair do Sistema
""")
def cadastrar_aluno(): #Cadastro do aluno [Opção 1]
    print('=-'*10, 'Cadastro do Aluno'.center(20), '=-'*10)
    nome_aluno = str(input('Nome: ')).title().strip()       
    alunos.append(nome_aluno)
    while True:
        media = str(input('Média (0 a 10): '))
        try:
            media = float(media)
            if media > 10 or media < 0:
                print(f'{vermelho}O número informado não está entre 0 e 10! Tente Novamente{reset}')
            else:
                medias.append(media)
                break
        except:
            print(erro_de_digitacao)
    while True:
        frequencia = str(input('Frequência (0 a 100%): '))
        try:
            frequencia = float(frequencia)
            if frequencia > 100 or frequencia < 0:
                print(f'{vermelho}O número informado não está entre 0 e 100! Tente Novamente{reset}')
            else:
                frequencias.append(frequencia)
                break
        except:
            print(erro_de_digitacao)
def diario_de_classe(pos): #Diário de Classe
    print(f'''Aluno: {alunos[pos]}
Média: {medias[pos]:.2f}
Frequência: {frequencias[pos]:.2f}
''')
def calcular_situacao(pos): #Calcular situação final de cada aluno
    if frequencias[pos] < 75:
        return f'{vermelho}Reprovado por faltas!{reset}'
    elif medias[pos] >= 7:
        return f'{verde}Aprovado{reset}'
    elif medias[pos] >= 5:
        return f'{azul}Recuperação{reset}'
    else:
        return f'{vermelho}Reprovado{reset}'
def estatisticas_da_turma(notas):
    soma_das_notas = 0
    maior_nota = 0
    for n in notas:
        if n > maior_nota:
            maior_nota = n
        soma_das_notas += n
    turma_media = soma_das_notas / len(notas)
    print(f'A média da turma: {turma_media:.2f}')
    print(f'A maior nota é: {maior_nota:.2f}')
while True:
    mostrar_menu()
    escolha_do_usuario = str(input("Informe a opção escolhida: ")).lower().strip()
    if escolha_do_usuario == '1':
        cadastrar_aluno()
        sleep(2)
    elif escolha_do_usuario == '2':
        quantidade_de_alunos = len(alunos)
        print('~'*15,'Diário de Classe', '~'*15)
        if quantidade_de_alunos == 0:
            print(f'{vermelho}Não há alunos cadastrados!{reset}')
        else:
            for i in range(0, quantidade_de_alunos):
                diario_de_classe(i)
                situacao_do_aluno = calcular_situacao(i)
                print(f'Status: {situacao_do_aluno}')
                print('=-'*12)
                sleep(1)
    elif escolha_do_usuario == '3':
        estatisticas_da_turma(medias)
        sleep(1)
    elif escolha_do_usuario == '4':
        break
    else:
        print("Opção inválida. Tente Novamente!")
        sleep(2.5)
