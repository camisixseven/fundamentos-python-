def verificar_chave():
    usuario = {
        "nome": input("Digite o nome: "),
        "idade": int(input("Digite a idade: ")),
        "email": input("Digite o e-mail: "),
        "cidade": input("Digite a cidade: ")
    }

    chave = input("\nDigite o nome da chave que deseja verificar: ")

    if chave in usuario:
        print("A chave existe no dicionário.")
    else:
        print("A chave não existe no dicionário.")


verificar_chave()