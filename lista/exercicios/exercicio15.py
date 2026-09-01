def adicionar_nota(notas, nota):
    notas.append(nota)

def remover_nota(notas, nota):
    if nota in notas:
        notas.remove(nota)
    else:
        print("Nota não encontrada na lista.")

def media_notas(notas):
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)

cadastro_notas = []

adicionar_nota(cadastro_notas, 8.0)
adicionar_nota(cadastro_notas, 6.5)
adicionar_nota(cadastro_notas, 9.0)

print(f"Notas cadastradas: {cadastro_notas}")
print(f"Média atual: {media_notas(cadastro_notas):.2f}")

nota_remover = float(input("Digite uma nota para remover: "))
remover_nota(cadastro_notas, nota_remover)

print(f"Notas atualizadas: {cadastro_notas}")
print(f"Nova média: {media_notas(cadastro_notas):.2f}")

adicionar_nota(cadastro_notas, 8.0)