# converter texto para maiúscula e minúscula
def formartar_nome(nome):
    nome_maiusculo = nome.upper()
    nome_minusculo = nome.lower()

    #nome minusculo
    nome_minusculo = nome.lower()

    # nome com primeira letra maiúscula:
    nome_camel_case = nome.capitalize()

    return (nome_maiusculo, nome_minusculo, nome_camel_case)

nome = input("digite seu nome: ")

    # print(formatar_nome(nome)[1])

banana, batata, cebola = formartar_nome(nome)
    print(f"nome maiúsculo: {banana}")
    print(f"nome minusculo: {batata}")
    print(f"nome camel case: {cebola}")

    # remover espaços desnecessários
def limpar_texto(texto):
    #remove espaços no inicio e no final do texto
    texto_limpo = texto.strip()
    return texto_limpo

texto_1 = "  aprender python é legal!!!!"
print(f"texto antes: {texto_1}")
print(f"texto antes: {limpar_texto(texto_1)}")

    # substituir palavras
def trocar_cidade(cidade):
    # troca uma palavra por outra
    texto_trocado = cidade.replace("São paulo ", "Piracicaba")
    return texto_trocado
cidade = input("digite seu cidade: ")
print(f"eu moro em: {trocar_cidade(cidade)}")

# contar caracteres ou ocorrencia
def analisar_texto(texto):
    # contar a quantidade de caracteres
    qtde_caracteres = len(texto)

    #contar a quantidade de ocorrencias
    qtde_letras_a = texto.strip().lower().count("a")

    return qtde_caracteres, qtde_letras_a

texto_2 = input("digite seu texto: ")
letra = input("digite uma letra: ")
caracteres, letras_a = analisar_texto(texto_2)

print(f"total de caracteres: {caracteres}")
print(f"total de letras a: {letras_a}")

# verificar