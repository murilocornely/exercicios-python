#Um engenheiro precisa monitorar o resfriamento de uma máquina. O reator inicia na temperatura de 150°C. 
#A cada segundo que passa, o sistema de resfriamento reduz a temperatura em 12°C. 
#Escreva um algoritmo usando while que exiba a temperatura segundo a segundo na tela. 
#O laço deve parar de rodar assim que a temperatura ficar abaixo de 40°C.
temperatura = 150
while temperatura >= 40:
    print(f'Temperatura: {temperatura}°C')
    temperatura -= 12
