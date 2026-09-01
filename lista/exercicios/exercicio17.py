def vender_produto(estoque, produto):
    if produto in estoque:
        estoque.remove(produto)
        print(f"Venda de '{produto}' concluída com sucesso.")
    else:
        print(f"O produto '{produto}' não está disponível.")
    return estoque

estoque = ["Mouse", "Teclado", "Monitor", "Webcam"]

print(f"Estoque inicial: {estoque}")
item_venda = input("Digite o equipamento que deseja vender: ")

estoque_atualizado = vender_produto(estoque, item_venda)
print(f"Estoque atualizado: {estoque_atualizado}")

vender_produto(estoque_atualizado, item_venda)