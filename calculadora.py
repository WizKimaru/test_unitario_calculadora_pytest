import math

class Calculadora:
    def soma(self, a, b):
        return a + b
    
    def subtracao(self, a, b):
        return a - b
    
    def multiplicacao(self, a, b):
        return a * b   

    def divisao(self, a, b):
        if b == 0:
            raise ValueError("Não é possível dividir por zero.")
        else:
            a / b
    
    def pontenciacao(self, a, b):
        return a ** b
    
    def raiz_quadrada(self, a):
        if a < 0:
            raise ValueError("O número deve ser positivo")
        else:
            return math.sqrt(a)
    
    def media(self, numeros):
        if not numeros:
            raise ValueError("Deve haver números na lista.")
        else:
            return sum(numeros) / len(numeros)
    
    def modulo(self, a):
        return abs(a)
