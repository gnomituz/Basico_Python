# Aprendendo sobre Fila
class Fila():
    def __init__(self):
        self.data = []

    def inserir(self, x):  # Inserindo elementos no final da fila
        self.data.append(x)

    def remover(self):  # Remover elementos no começo da fila
        if len(self.data) > 0:
            return self.data.pop(0)

    def top(self):
        if len(self.data) > 0:
            return self.data[0]

    def empty(self):
        return not len(self.data) > 0


f = Fila()

f.inserir(222)
f.inserir(54)
f.inserir(22)

f.remover()

if f.empty() == True:  # Verificando se a fila está vazia
    print(f'A fila está vazia')
else:
    # Acessando o elemento do começo da fila
    print(f'O proximo número da fila é {f.top()}')
