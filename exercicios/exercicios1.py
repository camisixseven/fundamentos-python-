def verifica_numero():
  entrada = input("Digite um número inteiro: ")
  numero = int(entrada)

  if numero > 0:
    print("O número é positivo.")
  elif numero < 0:
    print("O número é negativo.")
  else:
    print("O número é igual a zero.")

verifica_numero()
