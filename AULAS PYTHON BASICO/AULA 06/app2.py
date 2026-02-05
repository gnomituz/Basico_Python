# Aprendendo sobre pilhas, usando um conversor de decimal para binario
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


p = Pilha()

num = int(input(f'Digite o número decimal que você quer converter para binario: '))

if num == 0:
    print('O número decimal digitado em binário é 0')
else:
    while num > 0:
        resto = num % 2
        num = num//2
        p.push(resto)

    binario = ''
    while not p.empty():  # Esse bloco vai repetir até a pilha ficar vazia
        # Concatenando e colocando os numeros na ordem certa
        binario += str(p.pop())

    print(f'O número decimal digitado em binario é {binario}')
