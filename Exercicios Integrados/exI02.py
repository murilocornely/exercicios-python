from time import sleep
#Listas
lista_nomes = []
lista_emails = []
#Cores
reset = "\033[m"
azul = "\033[34m"
vermelho = "\033[31m"
verde = "\033[32m"
def mostrar_menu():
    print(f"""{'~'*8} Menu {'~'*8}
1. Cadastrar Candidato
2. Listar Candidatos
3. Sair do Programa
{'~'*22}
""")
def informar_nome():
    while True:
        nome = str(input('Nome: ')).title().strip()
        if nome == '':
            print(f'{vermelho}Erro! Tente Novamente{reset}')
        elif ' ' not in nome:
            print(f'O nome deve conter o sobrenome. {vermelho}Tente Novamente!{reset}')
        else:
            lista_nomes.append(nome)
            break
def mostrar_sufixo(email):
    sufixo = ''
    for i in range(1, 5):
        letra_atual = email[-i]
        sufixo += f'{letra_atual}'
        if letra_atual == '.':
            sufixo = sufixo[::-1]
            break
    return sufixo   
def informar_email():
    while True:
        email = str(input('E-mail: ')).lower().strip()
        if email == '':
            print(f'{vermelho}ERRO. Tente Novamente{reset}')
            continue
        sufixo = mostrar_sufixo(email)
        if ' ' in email:
            print(f'''{vermelho}{'x-'*31}x{reset}
Erro. Um e-mail não pode ter espaços internos. Tente Novamente!
{vermelho}{'x-'*31}x{reset}''')
        elif '@' not in email:
            print(f'{vermelho}Erro{reset}. Para um e-mail ser válido precisa conter o caracter {'@'}. {vermelho} Tente Novamente!{reset}')
        elif sufixo == '.com' or sufixo == '.br':
            lista_emails.append(email)
            break
        else:
            print(f'{vermelho}Erro{reset}. O e-mail precisa terminar com o sufixo {'.com'} ou {'.br'}.{vermelho} Tente Novamente!{reset}')
def listar_candidatos():
    for i in range(0, len(lista_nomes)):
        print(f'{'~'*8}{azul} Usuário {i + 1} {reset}{'~'*8}')
        print(f"""Nome: {lista_nomes[i]}
E-mail: {lista_emails[i]}
""")
        sleep(1.5)
while True:
    mostrar_menu()
    escolha_usuario = str(input('Informe a opção desejada: ')).strip()
    if escolha_usuario == '1':
        informar_nome()
        informar_email()
    elif escolha_usuario == '2':
        listar_candidatos()
    elif escolha_usuario == '3':
        break
    else:
        print(f'{vermelho}Opção incorreta. Apenas diga 1,2 ou 3.{reset}')    
