# Ordenando numeros no metodo de ordenação insertion sort
def insertion_sort(v):
 # Depois de definir a nossa função vamos iniciar o laço de repetição FOR, que percorre a lista começando pelo segundo numero(posição[1]),
 # e compara ele com o primeiro numero da lista(posição[0]).
 # Se caso o numero de posição[1] for menor eles iram trocar de posição,
 # depois o sistema vai comparar o terceiro numero da lista(posição[2]) com o numero da posição anterior,
 # caso o numero da posição[2] for menor vamos fazer a troca de posição.
 # E assim por diante o sistema vai ordenando em ordem crescente os numeros da lista(v).
    for i in range(1, len(v)):
        # Nesse momento estamos salvando o atual numero da lista na variavel 'x'.
        # No caso do primeiro uso do laço de repetição seria o segundo numero da lista(posição[1])
        x = v[i]
        # Agora vamos vamos armazenar na variavel 'j' o numero de posição anterior ao atual.
        # No caso do primeiro uso do laço de repetição seria o primeiro numero da lista(posição[0])
        j = i-1
        # Agora estamos dizendo ao sistema que enquanto o numero da variavel 'x' for menor que o numero da posição anterior entre no laço de repetição while.
        while j >= 0 and x < v[j]:
            # Na linha 19 estamos dizendo ao sistema para mover o numero que esta na posição anterior para frente, abrindo espaço para a variavel x
            v[j+1] = v[j]
            # Agora andamos uma posição para a esquerda, para continuar comparando a variavel x com os números anteriores
            j -= 1
        # Depois que o laço de repetição while termina, inserimos o numero da variavel x na posição correta
        v[j+1] = x


lista = [9, 10, 888, 5, 2, 9, 1, 3]
insertion_sort(lista)
print(lista)

# Para ordenar em decrescente é preciso mudar o sinal da condição que está na linha 17, onde 'x < v[j]' vai ficar 'x > v[j]'
