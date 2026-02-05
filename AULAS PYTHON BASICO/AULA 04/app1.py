# Caculadoras de Notas de uma escola, usando metodos, objeto, atributos e Classe
class Calculadora_Notas:
    def __init__(self, nome, n1, n2, n3, n4):
        self.nome = nome
        self.n1 = n1
        self.n2 = n2
        self.n3 = n3
        self.n4 = n4

    def Somar(self):
        soma = self.n1 + self.n2 + self.n3 + self.n4
        print(f'A soma das notas do aluno {self.nome} ficou {soma}!')

    def Media(self):
        soma = self.n1 + self.n2 + self.n3 + self.n4
        media = soma/4
        print(f'A média das notas do aluno {self.nome} ficou {media}!')


nome = input("Digite o nome do aluno: ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))

Aluno = Calculadora_Notas(nome, nota1, nota2, nota3, nota4)

Aluno.Somar()
Aluno.Media()
