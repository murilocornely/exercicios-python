#Faça um programa que percorra todos os números de 1 a 30 (utilizando o laço `for`).
#Dentro do laço, use uma estrutura condicional para verificar se o número atual é par. 
#Se for par, exiba-o na tela; se for ímpar, ignore e passe para o próximo.
for i in range(1,31):
    if i % 2 == 0:
        print(i)
