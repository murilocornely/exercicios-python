def vogais_no_texto(texto):
    while True:
        if 'a' in texto:
            print("tem vogal")
        elif 'e' in texto:
            print('tem vogal')
        elif 'i' in texto:
            print('tem vogal')
        elif 'o' in texto:
            print('tem vogal')
        elif 'u' in texto:
            print('tem vogal')
        else:
            print('não tem vogal')
        break
texto_do_usuario = str(input("Informe um texto qualquer: ")).lower().strip()
vogais_no_texto(texto_do_usuario)
