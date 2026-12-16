def validacao_de_emprestimo(renda, parcela, tempo_de_conta):
    if parcela <= (renda * 0.30) or tempo_de_conta > 24:
        return 'Aprovado'
    else:
        return 'Reprovado'
renda_do_usuario = float(input('Informe o valor de sua renda: R$'))
parcelas = int(input('Em quantas vezes quer parcelar o empréstimo: '))
tempo_da_conta = int(input('A quanto tempo você tem sua conta(em meses)? '))
print(f'O empréstimo foi {validacao_de_emprestimo(renda_do_usuario, parcelas, tempo_da_conta)}')
