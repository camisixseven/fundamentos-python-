def criar_ranking(pontuacoes):
    return sorted(pontuacoes, reverse=True)

pontos = []

print("Insira as pontuações dos jogadores:")
for i in range(4):
    pts = int(input(f"Pontuação do jogador {i+1}: "))
    pontos.append(pts)

ranking = criar_ranking(pontos)
print(f"Pontuações brutas: {pontos}")
print(f"Ranking final (do maior para o menor): {ranking}")

criar_ranking(pontos)