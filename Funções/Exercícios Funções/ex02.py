from time import sleep
def exibir_menu():  #Menu principal
    print(f"""{cor_amarelo}====== MENU DA PADARIA SÃO JOÃO =====
1. Ver Estoque     |
2. Ver Carrinho    |
3. Sair do Sistema |
============================{reset_de_cor}""")
carrinho_de_compras = 0
def exibir_estoque(): #Menu do estoque
    print(f"""{cor_azul}========= ESTOQUE =========
1. Comprar Pão       |  {cor_vermelho}R$0,70{cor_azul}
2. Torta de Morango  |  {cor_vermelho}R$17,90{cor_azul}
3. Empada            |  {cor_vermelho}R$3,00{cor_azul}
4. Pastel            |  {cor_vermelho}R$20,00{cor_azul}
5. Enroladinho       |  {cor_vermelho}R$3,90{cor_azul}
0. Voltar ao Menu    |
============================{reset_de_cor}""")
def divisao_de_secao():
    print('----------------------------')
def pausa():
    sleep(1.5)
pao = 0.70     #valores dos produtos
torta_de_morango = 17.90
empada = 3
pastel = 20
enroladinho = 3.90
reset_de_cor = "\033[m"     #Cores
cor_azul = "\033[34m"
cor_vermelho = "\033[31m"
cor_verde = "\033[32m"
cor_amarelo = "\033[33m"
cor_roxo =  "\033[35m"
while True:
    exibir_menu()
    pausa()
    opcao_do_usuario_no_menu= int(input('Qual opção você vai escolher? ')) #Usuário escolhe a opção
    pausa()
    if opcao_do_usuario_no_menu == 1: #Opção de Ver Estoque
        exibir_estoque()
        while True:
            escolha_de_compra_no_estoque = int(input('Informe o número do item que deseja comprar: ')) #Usuário escolhe opção do estoque
            pausa()
            if escolha_de_compra_no_estoque  == 1: #Opção de Comprar Pão
                print(f'{cor_verde}Pão adicionado ao Carrinho!{reset_de_cor}')
                carrinho_de_compras += pao
                pausa()
            elif escolha_de_compra_no_estoque == 2: #Torta de Morango
                print(f'{cor_verde}Torta de Morango adicionada ao Carrinho!{reset_de_cor}')
                carrinho_de_compras += torta_de_morango
            elif escolha_de_compra_no_estoque == 3: #Empada
                print(f'{cor_verde}Empada adicionada ao Carrinho!{reset_de_cor}')
                carrinho_de_compras += empada
            elif escolha_de_compra_no_estoque == 4: #Pastel
                print(f'{cor_verde}Pastel adicionado ao Carrinho!{reset_de_cor}')
                carrinho_de_compras += pastel
            elif escolha_de_compra_no_estoque == 5: #Enroladinho
                print(f'{cor_verde}Enroladinho adicionado ao Carrinho!{reset_de_cor}')
                carrinho_de_compras += enroladinho
            elif escolha_de_compra_no_estoque == 0: #Voltar para o Menu
                break
            else: #Exibir erro por conta do número digitado errado
                print(f'{cor_vermelho}Erro! Número Inválido{reset_de_cor}')
            divisao_de_secao()
    elif opcao_do_usuario_no_menu == 2:
        print(f"""{cor_roxo}======= Carrinho ======={reset_de_cor}
        {cor_azul}Valor: {carrinho_de_compras:.2f}{reset_de_cor}""")
        divisao_de_secao()
        pausa()
    elif opcao_do_usuario_no_menu == 3:
        break
print("Você saiu do sistema!")
    