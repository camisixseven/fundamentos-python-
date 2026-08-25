def menu():
    while True:
        print("\n--- MENU PRINCIPAL ---")
        print("1. Exibir números de 1 a 10")
        print("2. Exibir números pares (de 1 a 20)")
        print("3. Exibir tabuada")
        print("4. Sair")

        opcao = input("Escolha uma opção (1-4): ")

        if opcao == '1':
            print("\nNúmeros de 1 a 10:")
            i = 1
            while i <= 10:
                print(i)
                i += 1

        elif opcao == '2':
            print("\nNúmeros pares de 1 a 20:")
            i = 1
            while i <= 20:
                if i % 2 == 0:
                    print(i)
                i += 1

        elif opcao == '3':
            num = int(input("\nDigite o número da tabuada desejada: "))
            print(f"\nTabuada do {num}:")
            i = 1
            while i <= 10:
                print(f"{num} x {i} = {num * i}")
                i += 1

        elif opcao == '4':
            print("\nSaindo do programa. Até logo!")
            break

        else:
            print("\nOpção inválida! Escolha um número entre 1 e 4.")


# Para executar o menu:
menu()
