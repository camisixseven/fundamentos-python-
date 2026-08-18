def idade_pessoa ():
    idade = int(input("informe sua idade: "))

    if idade <= 12 :
        print("você é criança")

    elif 13 <= idade <= 17:
        print("você é adolecente")
    elif 18 <= idade <= 59:
        print("você é adulto")
    else:
        print("você é idoso")

idade_pessoa()