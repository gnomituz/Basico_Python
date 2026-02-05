# Memorização
def calcular_media(notas, aluno, memo={}):
    # Caso base: Se o aluno já foi calculado
    if aluno in memo:
        return memo[aluno]

    # Caso em que o aluno não foi processado, então calcula-se a média das suas notas
    media = sum(notas[aluno]) / len(notas[aluno])

    # Armazenando a média calculada no dicionário de memoização
    memo[aluno] = media

    return media


# Exemplo de uso: Criando um dicionario com a chave sendo o nome do aluno e as notas uma lista que corresponde a chave(aluno).
notas = {
    "Ismael": [5, 2.5558, 9, 2],
    "João": [8, 7, 9, 6],
    "Maria": [9, 9, 10, 8],
    "Pedro": [10, 10, 0, 0],
    "Ana": [10, 10, 9.558, 9]
}

# Calculando a média de alguns alunos
alunos = ["Ana", "Ismael", "João", "Maria", "Pedro"]

# Declarando a variavel "aluno" no laço de repetição.
# Onde cada string da lista "alunos" corresponde a variavel "aluno".
# Então a variavel "aluno" primeiro é igual a "Ana", depois "Ismael" e assim por diante.
for aluno in alunos:
    media = calcular_media(notas, aluno)
    # O .2f é para mostrar quantos numeros quero que mostre depois da casa da unidade
    print(f"A média das notas de {aluno} é {media:.2f}.")

# Recalcular para demonstrar que as médias já calculadas não são repetidas
print("\nRecalculando para mostrar que as médias não são recalculadas:")
for aluno in alunos:
    media = calcular_media(notas, aluno)
    print(f"A média das notas de {aluno} é {media:.2f}.")
