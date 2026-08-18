def classificar_triangulo():
    a = float(input("Digite o comprimento do primeiro lado: "))
    b = float(input("Digite o comprimento do segundo lado: "))
    c = float(input("Digite o comprimento do terceiro lado: "))

    if a + b > c and a + c > b and b + c > a:
        if a == b == c:
            print("Equilátero")
        elif a == b or a == c or b == c:
            print("Isósceles")
        else:
            print("Escaleno")
    else:
        print("Os lados informados não formam um triângulo válido.")

classificar_triangulo()