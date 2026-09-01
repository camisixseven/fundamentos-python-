def adicionar_produtos(compras, produtos):
    compras.extend(produtos)

def cancelar_compra(compras, produto):
    if produto in compras:
        compras.remove(produto)
    else:
        print(f"O produto '{produto}' não está na lista.")

# Programa principal
lista_compras = ["Sabão", "Detergente"]
novos_itens = ["Manteiga", "Suco", "Biscoito"]

adicionar_produtos(lista_compras, novos_itens)
print(f"Lista após adições: {lista_compras}")

cancelar = input("Digite um produto para cancelar da compra: ")
cancelar_compra(lista_compras, cancelar)

print(f"Lista final de compras: {lista_compras}")

adicionar_produtos(lista_compras, novos_itens)