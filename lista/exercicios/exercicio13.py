def adicionar_cliente(fila, cliente):
    fila.append(cliente)

def atender_cliente(fila):
    if fila:
        return fila.pop(0)
    return None

fila_atendimento = []

print("=== Cadastro na Fila ===")
while True:
    cliente = input("Digite o nome do cliente (ou 'fim' para terminar): ")
    if cliente.lower() == 'fim':
        break
    adicionar_cliente(fila_atendimento, cliente)

print(f"\nFila atual: {fila_atendimento}")

atendido = atender_cliente(fila_atendimento)
if atendido:
    print(f"Cliente sendo atendido agora: {atendido}")
    print(f"Fila restante: {fila_atendimento}")
else:
    print("A fila está vazia.")

atender_cliente(fila_atendimento)