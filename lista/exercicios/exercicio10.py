def inverter_lista(lista):
    return list(reversed(lista))


lista = []

quantidade = int(input("Quantos elementos você deseja adicionar? "))

for i in range(quantidade):
    elemento = input("Digite um elemento: ")
    lista.append(elemento)

print("Lista original:", lista)

lista_invertida = inverter_lista(lista)

print("Lista invertida:", lista_invertida)

inverter_lista(lista)