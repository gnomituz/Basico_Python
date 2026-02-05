# Ordenando uma lista no metodo de ordenação Marge sort
# No Marge sort a lista é divida pela metade até que cada numero seja uma lista,
# depois vamos juntando novamente as listas em ordem crescente.
def merge_sort(v, ini, fim):
    if ini < fim:
        meio = (ini + fim) // 2
        merge_sort(v, ini, meio) 
        merge_sort(v, meio+1, fim)
        intercala(v, ini, meio, fim)


def intercala(v, ini, meio, fim):
    Esquerda = v[ini:meio+1]
    Direita = v[meio+1:fim+1]
    # Colocamos um limite para o numero que está dentro da lista, no caso é 999
    Esquerda.append(999)
    Direita.append(999)
    i = 0
    j = 0
    for k in range(ini, fim+1):
        if Esquerda[i] <= Direita[j]:
            v[k] = Esquerda[i]
            i += 1
        else:
            v[k] = Direita[j]
            j += 1


lista = [22, 3, 7, 2, 1, 5, 4]
merge_sort(lista, 0, len(lista)-1)

print(lista)
