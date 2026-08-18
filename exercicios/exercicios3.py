
def idade():
        idade = int(input("Digite a sua idade: "))

        if idade < 0:
            print("Por favor, digite uma idade válida.")
        elif idade < 18:
            print("Menor de idade")
        else:
            print("Maior de idade")



idade()




