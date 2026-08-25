def maior_numero():
    maior = None
    continuar = 's'

    while continuar.lower() == 's':
        numero = float(input('Digite um número: '))

        if maior is None or numero > maior:
            maior = numero

        continuar = input('Deseja inserir outro número? (s/n): ')

    return maior


resultado = maior_numero()

if resultado is not None:
    print(f'O maior número informado foi: {resultado}')
else:
    print('Nenhum número foi digitado.')