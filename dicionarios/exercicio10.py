def controle_estoque():
    produto = {
        "nome": "Mouse",
        "preco": 80,
        "estoque": 10
    }

    quantidade = int(input("Digite a quantidade vendida: "))

    if quantidade <= produto["estoque"]:
        produto["estoque"] -= quantidade

        print("\nVenda realizada!")
        print("Produto:", produto["nome"])
        print("Preço: R$", produto["preco"])
        print("Estoque restante:", produto["estoque"])
    else:
        print("\nNão é possível realizar a venda.")
        print("Estoque disponível:", produto["estoque"])


controle_estoque()