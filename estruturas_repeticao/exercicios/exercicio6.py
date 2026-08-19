def somar_ate(numero):
    soma = 0
    for i in range(1, numero + 1):
        soma += i
    return soma

valor = int(input("Digite um número: "))
resultado = somar_ate(valor)
print(f"A soma de 1 até {valor} é: {resultado}")