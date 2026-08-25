def caixa_eletronico(valor):
    notas = [100, 50, 20, 10, 5, 2]
    print(f"Notas para o valor R$ {valor:.2f}:")

    for nota in notas:
        quantidade = valor // nota
        if quantidade > 0:
            print(f"{quantidade} nota(s) de R$ {nota}")
            valor %= nota

valor_saque = int(input("Digite o valor a ser sacado: R$ "))


caixa_eletronico(valor_saque)