def realizar_login():
    usuario_correto = "admin"
    senha_correta = "1234"

    usuario = input("Digite o nome de usuário: ")
    senha = input("Digite a senha: ")

    if usuario == usuario_correto and senha == senha_correta:
        print("Login realizado com sucesso")
    elif usuario == usuario_correto and senha != senha_correta:
        print("Senha incorreta")
    else:
        print("Usuário não encontrado")

realizar_login()