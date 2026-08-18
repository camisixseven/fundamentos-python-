# Operador and
def pode_dirigir():
    idade = int(input("Digite a idade: "))
    tem_habilitacao = True
    autorizado = idade >= 18 and tem_habilitacao

    print(f"usuario  pode dirigir? {autorizado}")

pode_dirigir()



