def cadastro_filmes():
    filme = {
        "titulo": input("Digite o título do filme: "),
        "ano": int(input("Digite o ano do filme: ")),
        "genero": input("Digite o gênero do filme: "),
        "notas": []
    }

    for i in range(5):
        nota = float(input(f"Digite a nota {i + 1}: "))
        filme["notas"].append(nota)

    media = sum(filme["notas"]) / len(filme["notas"])

    print("\nDADOS DO FILME:")
    print("Título:", filme["titulo"])
    print("Ano:", filme["ano"])
    print("Gênero:", filme["genero"])
    print("Notas:", filme["notas"])
    print("Média:", media)


cadastro_filmes()