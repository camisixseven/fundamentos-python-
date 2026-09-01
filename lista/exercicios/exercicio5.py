def remover_item(itens, posicao):
    return itens.pop(posicao)


itens = ["bolo", "brigadeiro", "cocada", "torta"]

print("Lista de itens:")
print(itens)

posicao = int(input("Digite a posição do item que deseja remover: "))

if 0 <= posicao < len(itens):
    removido = remover_item(itens, posicao)

    print(f"Elemento removido: {removido}")
    print("Lista atualizada:")
    print(itens)
else:
    print("Posição inválida.")

remover_item(itens, posicao)