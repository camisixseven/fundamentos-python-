def aluno_aprovado():
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))

    media = (nota1 + nota2) / 2

    if media >= 9:
        print("Aprovado")
    elif media >= 5 and media < 6:
        print("Aluno de recuperacão")
    else:
        print("reprovado")

aluno_aprovado()

def login():
    e_mail = "camilafer0555@gmail.com"
    senha = "1234"
    codigo_secreto = "#1234"

    email_input = input("Digite seu e-mail: ")
    senha_input = input("Digite sua senha: ")

    if email_input == e_mail and senha_input == senha:
        print("Logado")
              acessar_adm = (input('deseja acessar o administrativa(digite s ou n?:'))
            if acessar_adm == "s":
                codigo_secreto_input = input("Digite seu codigo secreto: ")
        if codigo_secreto_input == codigo_secreto:
            print("Logado")
        else:
            print("errado")
        elif acessar_adm == "n"
    print("ok. você acessou como usuario comum")
    else
print("invaido")

    else print("Email ou senha incorreto")

login()