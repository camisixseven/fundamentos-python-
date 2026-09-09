def reajuste_preco():
    produto = {
        "nome": input("Digite o nome do produto: "),
        "preco": float(input("Digite o preço atual: R$ "))
    }

    aumento = float(input("Digite o percentual de aumento: "))

    produto["preco"] += produto["preco"] * aumento / 100

    print("\nPRODUTO ATUALIZADO:")
    print("Nome:", produto["nome"])
    print("Novo preço: R$", format(produto["preco"], ".2f"))


reajuste_preco()