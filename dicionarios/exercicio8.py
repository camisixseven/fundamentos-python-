def sistema_login():
    usuario = {
        "login": input("Crie um login: "),
        "senha": input("Crie uma senha: ")
    }

    print("\nAgora faça o login.")

    login = input("Digite seu login: ")
    senha = input("Digite sua senha: ")

    if login == usuario["login"] and senha == usuario["senha"]:
        print("Login realizado com sucesso!")
    else:
        print("Login ou senha incorretos.")


sistema_login()