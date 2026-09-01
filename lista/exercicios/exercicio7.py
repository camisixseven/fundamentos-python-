def quantidade_elementos(lista):
    return len(lista)


frutas = []

quantidade = int(input("Quantas frutas você quer adicionar? "))

for i in range(quantidade):
    fruta = input("Digite o nome da fruta: ")
    frutas.append(fruta)

print("Lista de frutas:", frutas)

resultado = quantidade_elementos(frutas)

print("Quantidade de frutas:", resultado)

quantidade_elementos(frutas)