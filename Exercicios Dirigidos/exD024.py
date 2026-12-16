# Sistemas de atendimento telefônico eletrônico (URA) redirecionam o cliente dependendo do botão digitado no teclado do celular. 
# Crie um script que exiba um menu de opções:
# `1 - Suporte Técnico`, 
# `2 - Financeiro/Segunda Via`,
# `3 - Cancelamentos`, 
# `4 - Falar com Atendente`. 
# O programa deve ler a opção escolhida pelo usuário e, utilizando `elif`, exibir uma mensagem personalizada simulando o encaminhamento.
# Caso o usuário digite um número fora do menu, o bloco `else` deve alertar sobre a opção inválida.
print(" 1 - Suporte Técnico \n 2 - Financeiro/Segunda Via \n 3 - Cancelamentos \n 4 - Falar com Atendente \n")
opçao_do_usuário = int(input("Informe a sua opção: "))
if opçao_do_usuário == 1:
    print("Direcionando para o Suporte Técnico.")
elif opçao_do_usuário == 2:
    print("Direcionado para o Financeiro/Segunda Via.")
elif opçao_do_usuário == 3:
    print("Direcionando para a aba Cancelamentos.")
elif opçao_do_usuário == 4:
    print("Você entrou na linha, a qualquer momento será atendido.")
else:
    print("Opção Inválida! Tente Novamente.")
