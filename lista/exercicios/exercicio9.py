def ordenar_nomes(nomes):
    return sorted(nomes)


nomes = []

quantidade = int(input("Quantos nomes você deseja adicionar? "))

for i in range(quantidade):
    nome = input("Digite um nome: ")
    nomes.append(nome)

print(f"Lista original: {nomes}")

nomes_ordenados = ordenar_nomes(nomes)

print(f"Nomes em ordem alfabética: {nomes_ordenados}")

ordenar_nomes(nomes_ordenados)