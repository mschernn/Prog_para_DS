# Paradigma funcional
def dobro(x):
    return x * 2
numeros = [1, 2, 3, 4, 5]
resultado = list(map(dobro, numeros))

#Paradigma orientado a objetos
class Calculadora:
    def __init__(self, valores):
        self.valores = valores
    def somar(self):
        return sum(self.valores)
calc = Calculadora(resultado) # 00
print('Soma final:')