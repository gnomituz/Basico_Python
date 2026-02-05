# Ordenando numeros no metodo de ordenação bubble sort
# Esse metodo funciona comparando pares da lista, começando da posição[0] e [1], se caso o numero for maior que o numero da proxima posição eles iram trocar de lugar.
# Mas se caso for menor o sistema vai comparar a proxima dupla.
# Esse sistema faz com que a cada rodada o maior numero da lista fique em ultimo, até que no final todos fiquem organizados em ordem crescente.
def bubble_sort(v):
    # O codigo começa com um laço de repetição externo, que vai controlar o numero de rodadas da lista(no caso a quantidade de numero da lista - 1).
    for i in range(len(v)-1):
        # Nesse for estamos evitando comparar o numero que está no final, economizando tempo
        for j in range(len(v)-i-1):
            # Na condicional a seguir vamos comparar o numero que está na posição atual e o proximo,
            # Se caso o numero de posição atual for maior vamos troca-los de posição.
            if (v[j] > v[j+1]):
                v[j], v[j+1] = v[j+1], v[j]


lista = [5, 8, 5, 9, 11, 120, 1]
bubble_sort(lista)
print(lista)

# Caso você queira fazer a ordenação de forma crescente é só mudar o sinal de maior(>) da linha 12 para menor(<)
