# Busca Binaria de 100 numeros inteiros que vao de 0 a 1000 aleatoriamente
import bisect
lista = [534, 1, 395, 578, 620, 228, 786, 326, 505, 926,
         402, 292, 885, 333, 979, 314, 871, 811, 901, 19,
         821, 833, 405, 168, 150, 775, 192, 441, 469, 659,
         705, 390, 480, 863, 383, 20, 861, 496, 945, 868,
         71, 101, 701, 525, 730, 605, 346, 706, 546, 965,
         716, 134, 99, 133, 240, 718, 669, 740, 90, 336,
         137, 910, 698, 723, 547, 998, 489, 610, 406, 396,
         332, 178, 379, 763, 159, 535, 598, 242, 538, 318,
         530, 362, 515, 758, 552, 975, 729, 680, 689, 757,
         154, 613, 110, 366, 608, 858, 145, 521, 53, 637]

# Organizando a lista em ordem crescente alterando ela
lista.sort()

n = int(input("Digite um número inteiro positivo e vamos te retornar a posição dele na lista: "))

# Aqui o bisect_left procura qual a posicao o número da variavel n está
indice = bisect.bisect_left(lista, n)

# Aqui garantimos que o numero da variavel n e a posição dela realmente esteja na lista.
# O 'indice < len(lista)'garante que o índice está dentro da lista. E 'lista[indice] == 5' confirma se o número na posição é mesmo o n.
if indice < len(lista) and lista[indice] == n:
    print(f"Número encontrado na posição[{indice}] da lista.")
else:
    print("Número não encontrado na lista.")
