def desconto():

    valor = float(input("digite o valor : "))

    if valor <= 100:
        print("sem desconto")

    elif 101 <= valor <= 500:
        desconto = 10
        valor_desconto = valor / desconto
        print(f"10% de desconto {valor_desconto}")

    else:
        desconto = 15
        valor_desconto = valor / desconto
        print(f"15% de desconto {valor_desconto}")

desconto()