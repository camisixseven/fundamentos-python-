def contar_pares(inicio, fim):
    quantidade_pares = 0

    for numero in range(inicio, fim + 1):
        if numero % 2 == 0:
            quantidade_pares += 1
    return quantidade_pares


valor_inicio = int(input("Digite o valor inicial: "))
valor_fim = int(input("Digite o valor final: "))

total = contar_pares(valor_inicio, valor_fim)
print(f"A quantidade de números pares entre {valor_inicio} e {valor_fim} é: {total}")