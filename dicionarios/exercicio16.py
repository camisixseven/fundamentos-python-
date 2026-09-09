def lista_compras():
    compra = {
        "cliente": input("Digite o nome do cliente: "),
        "produtos": []
    }

    for i in range(5):
        produto = input(f"Digite o produto {i + 1}: ")
        compra["produtos"].append(produto)

    print("\nCOMPRA:")
    print("Cliente:", compra["cliente"])
    print("Produtos:")

    for produto in compra["produtos"]:
        print("-", produto)


lista_compras()