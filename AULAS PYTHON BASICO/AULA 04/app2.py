# Criando a classe Carro
class Carro:
    # Criando Atributos
    def __init__(self, cor, marca, modelo, ano):
        self.cor = cor
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.velocidade = 0

    # Criando Metodos
    def acelerar(self):
        self.velocidade += 10
        print(f"{self.modelo} agora está a {self.velocidade} km/h")

    def frear(self):
        print(f"O {self.modelo} está freando.")

    def virar(self):
        print(f"O {self.modelo} está virando.")


# Criando um objeto da classe Carro
meu_carro = Carro("Preto", "Chevrolet", "Celta", 2015)
Carro_2 = Carro("Vermelho", "Nissan", "Kiks", 2016)

# Usando os métodos do objeto meu_carro
meu_carro.acelerar()
meu_carro.acelerar()
meu_carro.frear()
meu_carro.virar()

# Usando o método do objeto Carro_2
Carro_2.frear()
