# Criando uma lista de 100 numeros inteiros que vao de 0 a 100, mas os numero vão estar sem ordem
import random

lista = random.sample(range(0, 101), 100)

# Ordenando a lista sem altera-la, assim criando uma nova variavel com a lista organizada.
lista_ordenada = sorted(lista)

print(lista)
print(lista_ordenada)
