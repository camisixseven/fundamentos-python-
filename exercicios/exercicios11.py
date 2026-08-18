def calcular_imc():


        peso = float(input("Digite seu peso em kg: "))
        altura = float(input("Digite sua altura em metros: "))

        imc = peso / (altura * altura)

        if imc < 18.5:
            peso1 = "Abaixo do peso"
            print(peso1)
        elif 18.5 <= imc <= 24.9:
            peso2 = "Peso normal"
            print(peso2)
        elif 25 <= imc <= 29.9:
            peso3 = "Sobrepeso"
            print(peso3)
        else:
            peso4 = "Obesidade"
            print(peso4)






calcular_imc()
