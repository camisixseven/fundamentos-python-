def mostrar_primos(inicio, fim):
    print(f"Números primos entre {inicio} e {fim}:")

    for numero in range(inicio, fim + 1):
        if numero > 1:
            eh_primo = True
            for i in range(2, numero):
                if numero % i == 0:
                    eh_primo = False
                    break
            if eh_primo:
                print(numero)

valor_inicio = int(input("Digite o valor inicial: "))
valor_fim = int(input("Digite o valor final: "))

mostrar_primos(valor_inicio, valor_fim)