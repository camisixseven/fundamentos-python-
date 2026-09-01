def remover_produto(produtos, produto):
    produtos.remove(produto)


produtos = ["bolo", "brigadeiro", "cocada", "torta"]

print("Lista de produtos:")
print(produtos)

produto = input("Digite o nome do produto que deseja remover: ")

if produto in produtos:
    remover_produto(produtos, produto)
    print("Produto removido com sucesso!")
else:
    print("Produto não encontrado.")

print("Lista atualizada de produtos:")
print(produtos)

remover_produto(produtos, produto)