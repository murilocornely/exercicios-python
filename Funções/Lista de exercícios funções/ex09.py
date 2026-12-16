def verificador_maioridade(ano_nascimento, ano_atual):
    idade = ano_atual - ano_nascimento
    if idade >= 18:
        return True, idade
    else:
        return False, idade
ano_atual = int(input('Informe o ano atual: '))
ano_de_nascimento = int(input('Informe o seu ano de nascimento: '))
idade = verificador_maioridade(ano_de_nascimento, ano_atual)[1]
print(f'Status de Maioridade: {verificador_maioridade(ano_de_nascimento, ano_atual)[0]}\nSua idade é de {idade} anos.')
