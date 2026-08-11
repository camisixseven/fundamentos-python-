def kWh():

    consumo = float(input("Digite o valor do consumo: "))
    preço = float(input("qual o valor do preço:"))

    valor = (consumo * preço)
    print(f"o valor é {valor}")

kWh()
