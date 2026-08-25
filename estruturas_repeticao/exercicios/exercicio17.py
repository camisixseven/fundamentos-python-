def jogo_adivinhacao(numero_secreto):
    palpite = None
    tentativas = 0

    print("Bem-vindo ao jogo de adivinhação!")

    while palpite != numero_secreto:
        palpite = int(input("Digite o seu palpite: "))
        tentativas += 1

        if palpite < numero_secreto:
            print("O número secreto é maior!")
        elif palpite > numero_secreto:
            print("O número secreto é menor!")
        else:
            print(f"Parabéns! Você acertou o número em {tentativas} tentativa(s).")


numero_definido = 42

jogo_adivinhacao(numero_definido)