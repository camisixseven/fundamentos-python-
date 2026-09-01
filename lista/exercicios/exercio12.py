def calcular_media(notas):
    total = sum(notas)
    quantidade = len(notas)
    return total / quantidade


notas = []

quantidade = int(input("Quantas notas você deseja adicionar? "))

for i in range(quantidade):
    nota = float(input("Digite uma nota: "))
    notas.append(nota)

media = calcular_media(notas)

print("Notas:", notas)
print("Média:", media)

calcular_media(notas)