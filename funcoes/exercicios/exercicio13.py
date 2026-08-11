def identidade():
    salario = float(input('Qual o seu salario fixo: '))
    valor = float(input('Qual o valor das vendas: '))
    percentual = float(input('Qual o percentual de comissão: '))

    salariofinal = salario + (salario * percentual)

identidade()