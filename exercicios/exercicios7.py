def temperatura():
    temperatura = float(input("Digite a temperatura: "))

    if temperatura < 15:
        print("está frio")
    elif 15 <= temperatura <= 25:
        print("agradavél")
    else:
        print("quente")
temperatura()