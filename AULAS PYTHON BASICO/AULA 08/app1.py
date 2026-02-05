# Busca Linear, ela é uma busca mais lenta, mas não precisamos ordenar a nossa lista.
lista = [9, 2, 1, 3, 5, 6, 4, 8, 7, 0]
n = int(input("Digite um número inteiro positivo e vamos te retornar a posição dele na lista: "))

if n in lista:
    posicao = lista.index(n)
    print(f"Número encontrado na posição[{posicao}] da lista.")
else:
    print("Número não encontrado na lista.")
