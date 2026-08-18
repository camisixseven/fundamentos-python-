def operação():

    numero1 = int(input("digite um numero: "))
    numero2 = int(input("digite outro numero: "))
    operação = (input("qual operação deseja usar?"))

    if operação == "+":
        resultado = numero1 + numero2
        print(resultado)
    elif operação == "-":
        resultado = numero1 - numero2
        print(resultado)
    elif operação == "*":
        resultado = numero1 * numero2
        print(resultado)
    else :
        resultado = numero1 / numero2
        print(resultado)
operação()