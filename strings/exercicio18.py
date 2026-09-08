def validar_senha(senha):
    tem_tamanho = len(senha) >= 8
    tem_letra = False
    tem_numero = False
    tem_espaco = False

    for caractere in senha:
        if caractere.isalpha():
            tem_letra = True

        if caractere.isdigit():
            tem_numero = True

        if caractere.isspace():
            tem_espaco = True

    if tem_tamanho and tem_letra and tem_numero and not tem_espaco:
        print("Senha válida!")
    else:
        print("Senha inválida!")


senha = input("Digite uma senha: ")

validar_senha(senha)