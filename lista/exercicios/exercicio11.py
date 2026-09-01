def somar_numeros(numeros):
    return sum(numeros)


numeros = []

quantidade = int(input("Quantos números você deseja adicionar? "))

for i in range(quantidade):
    numero = int(input("Digite um número: "))
    numeros.append(numero)

resultado = somar_numeros(numeros)

print("Lista de números:", numeros)
print("Soma dos números:", resultado)

somar_numeros(numeros)