def fatorial(numero):
    if numero < 0:
        return "Não existe fatorial para números negativos."

    resultado = 1
    for i in range(numero, 0, -1):
        resultado *= i

    return resultado

num = int(input("Digite um número inteiro: "))

resultado_fatorial = fatorial(num)
print(f"O fatorial de {num} é: {resultado_fatorial}")