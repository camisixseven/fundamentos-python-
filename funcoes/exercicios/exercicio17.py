def troca_valores():
  num1 = float(input("Digite o primeiro número: "))
  num2 = float(input("Digite o segundo número: "))

  num1, num2 = num2, num1

  print(f"Depois da troca: num1 = {num1}, num2 = {num2}")



troca_valores()



