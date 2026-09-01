def encontrar_produto(produtos, produto):
    posicao = produtos.index(produto)
    return posicao


produtos = ["bolo", "brigadeiro", "cocada", "torta"]

print("Produtos:", produtos)

produto = input("Digite o produto que deseja encontrar: ")

posicao = encontrar_produto(produtos, produto)

print("O produto está na posição:", posicao)

encontrar_produto(produtos, produto)