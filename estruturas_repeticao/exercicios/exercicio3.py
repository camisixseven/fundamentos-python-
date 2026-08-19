def mostrar_pares():
    numero = int(input("digite um numero: "))
    for i in range(1, numero + 1):
        if i % 2 == 0:
            print(i)

mostrar_pares()