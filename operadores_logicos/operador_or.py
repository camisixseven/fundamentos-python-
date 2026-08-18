# Operador or

def posso_comprar():
    tem_cartao = False
    tem_dinheiro = bool(input(f'você tem dinheiro para comprar?'))
    autorizado = tem_dinheiro or tem_cartao
    print(f"vou comer um BK hoe? {autorizado}")

posso_comprar()
