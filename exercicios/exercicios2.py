def verifica_par_impar():
    entrada = input("Digite um número inteiro: ")
    numero = int(entrada)
    if numero % 2 == 0:
        print(f"O número {numero} é par.")
    else:
        print(f"O número {numero} é ímpar.")

verifica_par_impar()
