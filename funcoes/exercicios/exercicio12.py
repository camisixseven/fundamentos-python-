def identidade():
    produto = float(input('Digite o valor do produto: '))

    desconto = float(input('Digite o valor do desconto: '))

    valor_desconto = produto * (desconto / 100)
    preco_final = produto - valor_desconto
    print(f'o valor final é {preco_final}')

identidade()