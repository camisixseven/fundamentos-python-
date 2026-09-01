def ordenar_numeros(numeros):
    return sorted(numeros)


numeros = []

quantidade = int(input("Quantos números você deseja adicionar? "))

for i in range(quantidade):
    numero = int(input("Digite um número inteiro: "))
    numeros.append(numero)

print("Lista original:", numeros)

lista_ordenada = ordenar_numeros(numeros)

print("Lista em ordem crescente:", lista_ordenada)

ordenar_numeros(numeros)