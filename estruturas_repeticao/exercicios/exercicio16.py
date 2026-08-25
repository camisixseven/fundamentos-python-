def validar_senha(senha_correta):
    tentativas = 3

    while tentativas > 0:
        senha_digitada = input("Digite a senha: ")

        if senha_digitada == senha_correta:
            print("Acesso permitido!")
            return True
        else:
            tentativas -= 1
            if tentativas > 0:
                print(f"Senha incorreta! Você ainda tem {tentativas} tentativa(s).")
            else:
                print("Acesso bloqueado! Número máximo de tentativas excedido.")
                return False


senha_cadastrada = "1234"

validar_senha(senha_cadastrada)