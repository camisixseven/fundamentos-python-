def mostrar_multiplos(numero):
    print(f"Os 10 primeiros múltiplos de {numero} são:")
    for i in range(1, 11):
        multiplo = numero * i
        print(f"{numero} x {i} = {multiplo}")

num = int(input("Digite um número inteiro: "))

mostrar_multiplos(num)

