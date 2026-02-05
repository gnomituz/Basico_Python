# Aprendendo sobre pilhas
class Pilha():
    def __init__(self):  # Definindo a função init, inicializando uma lista onde vai ser armazenado os elementos da pilha
        self.data = []

    def push(self, x):  # Empilhando um elemento na pilha
        self.data.append(x)

    def pop(self):  # Desempilhando um elemento na pilha
        if len(self.data) > 0:
            return self.data.pop(-1)

    def top(self):  # Acessando um elemento do topo da pilha, mas sem desempilha-lo
        if len(self.data) > 0:
            return self.data[-1]

    def empty(self):  # Verificando se a pilha está vazia
        return not len(self.data) > 0


p = Pilha()  # Instanciando a classe Pilha

p.push(2)  # Adicionando um elemento a pilha com o push
p.push(4)
p.push(1)

p.pop()  # Desempilhando o elemento do topo da pilha


if p.empty() == True:  # Verificando se a pilha está vazia
    print(f'A pilha está vazia')
else:
    # Acessando o elemento do topo da lista
    print(f'Esse é o número que está no topo da pilha: {p.top()}')
