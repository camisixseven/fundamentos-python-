def calcular_consumo():
    distancia = float(input("Digite a distância percorrida (em km): "))
    combustivel = float(input("Digite a quantidade de combustível gasto (em litros): "))

    if combustivel <= 0:
        print("A quantidade de combustível deve ser maior que zero.")
    

    consumo_medio = distancia / combustivel
    print(f"O consumo médio é de {consumo_medio:.2f} km/L")


calcular_consumo()
