def mostrar_nomes(nomes):
    for nome in nomes:
        print(f"o nome do lista é: {nome}")

lista_de_nomes = ["camila", "rosolina", "manu", "niki"]
mostrar_nomes(lista_de_nomes)

#adicionando novo nome na lista
def adicionar_nome(nomes, nome):
    nomes.append(nome)
    print(nomes)

adicionar_nome(lista_de_nomes,  "camila")


def adicionar_nome_posicao(nomes, nome, posicao):
    nomes.append(posicao, nome)
    print(f"o nome {nome} foi inserido na posicao {posicao} da lista: {nomes}")

adicionar_nome_posicao(lista_de_nomes, "camila", 2)

# juntando duas listas
def juntar_nomes(nomes, novos_nomes):
    nomes.extend(novos_nomes)
    print(f"os novos nomes {novos_nomes} foram inseridos na lista: {nomes}")

novos_nomes = ["niki", "aura"]
juntar_nomes(lista_de_nomes, novos_nomes)

#removendo itens da lista
def remover_nome_pelo_valor(nomes, nome):
    if nome not in nomes:
        print('este nome não existe na lista')
    else:
        nomes.remove(nome)
        print(f"o nome {nome} foi removido na lista: {nomes}")

remover_nome_pelo_valor(lista_de_nomes, "camila")


#removendo nome pelo indice
def remover_nome_indice(nomes, posicao):
    nomes.pop(posicao)
    print(f"o nome da posição {posicao} é {nomes[posicao]} foi removido")

remover_nome_indice(lista_de_nomes, 4)

#descobrindo a posição (index) pelo nome
def encontrar_posicao_pelo_valor(nomes, nome):
    if nome not in nomes:
        print("nome nãoencontrado!")
    else:
    posicao = nomes.index(nome)
    print(f"a posição do nome {nome}  é {posicao}")

encontrar_posicao_pelo_valor(lista_de_nomes, "camila")

#contando elementos na lista
def quantidade_de_nomes(nomes):
    quantidade = len(nomes)
    print(f'quantidade de nomes da lista é {quantidade}')

quantidade_de_nomes(lista_de_nomes)

#ordenando os elementos da lista
def ordenar_nomes(nomes):
    lista_de_nomes_ordenados = sorted (nomes, reverse=True)
    print(f"a lista ordenada é {lista_de_nomes_ordenados}")

ordenar_nomes(lista_de_nomes)

#calcular media
def calcular_media(notas):
    total = sum(notas)
    quantidade = len(notas)
    media = (total / quantidade)
    print(f"a media das notas é {media}")

notas_semestre = [7.8, 6.5, 9, 8.7, 9.5]
calcular_media(notas_semestre)

def gerenciar_notas(notas, nova_nota):
    notas.append(nova_nota)
    notas_ordenadas = sorted (notas)

    media = sum(notas) / len(notas)

    return notas_ordenadas, media

notas_ordenadas, batata = (notas_semestre, [6.7])
print(f"notas odenadas = {notas_ordenadas}")
print(f"a media das notas é {batata}")

#lista de listas

def adicionar_produto(produtos, produto):
    produto.append(produto)
    print(f'minha lista de produtos {produto[2][0]}')



lista_produtos = [
    ["arroz", 2, 32.00],
    ["feijão", 3, 8.50]
]
novo_produto = ["café", 2, 28.00]
adicionar_produto(lista_produtos, novo_produto)


def quantidade_total_produtos(produtos):
    quantidades = []

    for produto in produtos:
        print(f'rodando laço for em lista_produtos: {produto[1]}')
        quantidades.append(produto[1])

    return sum(quantidades)

quantidade_produtos = quantidade_total_produtos(lista_produtos)
print(f"quantidade total de produtos: {quantidade_produtos}")


def valor_total_produtos(produtos):
    valores = []
    for produto in produtos:
        #valor = produto[1] * produto[2]
        valores.append(produto[1] * produto[2])

    return sum(valores)

preco_total_produtos = valor_total_produtos(lista_produtos)
print(f'o valor total dos produtos é {preco_total_produtos}')



