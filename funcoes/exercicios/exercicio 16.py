def calcular_imc():
    peso = float(input("Digite o seu peso (kg): "))
    altura = float(input("Digite a sua altura (m): "))

    imc = peso / (altura ** 2)

    print(f"Seu IMC é: {imc}")

calcular_imc()