def converter_anos():
    anos = int(input("Digite quantos anos deseja converter: "))
    meses = anos * 12
    dias = anos * 365

    print(f"Idade aproximada:")
    print(f"● {meses} meses")
    print(f"● {dias} dias")


converter_anos()
