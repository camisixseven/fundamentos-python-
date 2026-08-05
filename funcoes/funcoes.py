def exibir_mensagem():
    print('hello my babys !!!')


def somar():
    valor1 = 50
    valor2 = 60
    total = valor1 + valor2
    print(f'o resultado da soma é {total}')

def calcular_media():
        valor1 = float(input('digite o primeiro valor: '))
        valor2 = float(input('digite o segundo valor: '))
        media = (valor1 + valor2) / 2
        return media

exibir_mensagem()
somar()

nota_final = calcular_media()
print(f'a nota final é {nota_final}')


