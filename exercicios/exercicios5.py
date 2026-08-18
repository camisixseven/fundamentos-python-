def avaliar():
    
        nota = float(input("Digite uma nota de 0 a 10: "))

        if nota <= 4:
            print("Insuficiente")
        elif nota <= 6:
            print("Regular")
        elif nota <= 8:
            print("Bom")
        else:
            print("Excelente")

avaliar()