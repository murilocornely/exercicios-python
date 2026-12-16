from time import sleep
def exibir_cabecalho(titulo): #Função do Cabeçalho
    print(f"""{cor_do_cabecalho}*************************
{titulo}
*************************{cor_padrao}""")
def exibir_menu_de_cores(): #Função do Menu das cores
    print(f"""------ Cores ------
1. Padrão
2. {cor_vermelho}Vermelho{cor_padrao}
3. {cor_verde}Verde{cor_padrao}
4. {cor_amarelo}Amarelo{cor_padrao}
5. {cor_azul}Azul{cor_padrao}
6. {cor_roxo}Roxo{cor_padrao}
7. {cor_ciano}Ciano{cor_padrao}
-------------------""")
cor_padrao = "\033[m"    #Cores
cor_vermelho = "\033[31m"
cor_verde = "\033[32m"
cor_amarelo = "\033[33m"
cor_azul = "\033[34m"
cor_roxo =  "\033[35m"
cor_ciano = "\033[36m"
titulo = str(input("Diga o título do cabeçalho: ")).upper().strip() #titulo do cabeçalho
sleep(1)
exibir_menu_de_cores()
sleep(1)
escolha_da_cor = int(input("Qual cor você quer o cabeçalho? "))
match escolha_da_cor: #opções de cores
    case 1:
        cor_do_cabecalho = cor_padrao
    case 2:
        cor_do_cabecalho = cor_vermelho
    case 3:
        cor_do_cabecalho = cor_verde
    case 4:
        cor_do_cabecalho = cor_amarelo
    case 5:
        cor_do_cabecalho = cor_azul
    case 6:
        cor_do_cabecalho = cor_roxo
    case 7:
        cor_do_cabecalho = cor_ciano
    case _:
        print(f"{cor_vermelho}Valor inválido!{cor_padrao}")
sleep(2)
exibir_cabecalho(titulo)
