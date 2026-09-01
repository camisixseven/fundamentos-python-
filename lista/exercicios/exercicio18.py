def analisar_temperaturas(temperaturas):
    qtd = len(temperaturas)
    soma = sum(temperaturas)
    media = soma / qtd if qtd > 0 else 0
    ordenadas = sorted(temperaturas)
    return qtd, soma, media, ordenadas

medicoes = []

print("Digite 4 temperaturas registradas:")
for i in range(4):
    temp = float(input(f"Temperatura {i+1} (°C): "))
    medicoes.append(temp)

quantidade, total_soma, media_temp, ordem = analisar_temperaturas(medicoes)

print("\n--- Relatório de Análise ---")
print(f"Quantidade de medições: {quantidade}")
print(f"Soma das temperaturas: {total_soma:.1f}°C")
print(f"Média das temperaturas: {media_temp:.1f}°C")
print(f"Temperaturas ordenadas: {ordem}")

analisar_temperaturas(medicoes)