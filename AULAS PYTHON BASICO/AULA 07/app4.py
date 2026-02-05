# Ordenando uma lista no metodo de ordenação Quick sort
# Nesse metodod dividimos o cetor principal em dois vetores.
# Ordenar de forma que os numeros à esquerda do pivô são menores ou iguais e o da direita maiores ou iguais.
# E depois esse processo é rfepetido diversas vezes ate que os vetores tenham apenas um numero e depois vamos ordenalos em ordem crescente.
def quick_sort(v, ini, fim):
    meio = (ini + fim) // 2
    pivo = v[meio]
    i = ini
    j = fim
    while i < j:
        while v[i] < pivo:
            i += 1
        while v[j] > pivo:
            j -= 1
        if i <= j:
            v[i], v[j] = v[j], v[i]
        i += 1
        j -= 1
    if j > ini:
        quick_sort(v, ini, j)
    if i < fim:
        quick_sort(v, i, fim)


lista = [2, 33, 7, 8, 1]
quick_sort(lista, 0, len(lista)-1)

print(lista)
