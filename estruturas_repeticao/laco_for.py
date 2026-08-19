# laço for simples
import time

def mostrar_numrero():
    for i in range(1, 6):
        print(f"o numero atual é {i}")
        time.sleep(5)


#mostrar_numrero()

def mostrar_numrero_alternado():
    for num in range(0, 20, 5):
        print(f'o numero atual é {num}')

#mostrar_numrero_alternado():

def somar_numeros():
    total = 0
    for valor in range(1, 20):
        total += valor
        print(total)

#somar_numeros()

def mostrar_numeros_pares():
    for numero in range(1, 21):
        if numero / 2 == 0:
            print(numero)

#mostrar_numeros_pares

def mostrar_item_da_lista():
    sacola_de_fruta = ["maça", "banana", "morango", "framboesa"]
    for fruta in sacola_de_fruta:
        print(f"na minha sacola contém {fruta}")

#mostrar_item_da_lista()

def laco_aninhado():
    nomes = ["renan", "moises", "rafael"]
    notas = [8, 9, 10]
    for nome in nomes:
        print(f"nome do aluno: {nome}")
        for nota in notas:
            print(f"nota do aluno: {nota}")

laco_aninhado()

