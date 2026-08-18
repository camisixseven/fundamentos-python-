# Operadores and e or

def posso_entrar_no_show_do_veigh():
    possui_ingresso = True
    idade = int(input("Digite a idade? "))
    nome_esta_na_lista = bool(input("Seu nome esta na lista? "))
    posso_entrar = idade >= 18 and nome_esta_na_lista or possui_ingresso

    posso_entrar = (nome_esta_na_lista or possui_ingresso) and idade >= 18

    print(f"vou conseguir entrar no show? {posso_entrar}")

posso_entrar_no_show_do_veigh()


