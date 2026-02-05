# Projeto de leitura de um arquivo

# Define uma função chamada readFile que recebe um parâmetro filename, que é o nome ou caminho do arquivo que você quer abrir.
def readFile(filename):
    # Abre o arquivo no modo de leitura ("r", que é a mesma coisa que read).
    infile = open(filename, "r")
    # Lê todo o conteúdo do arquivo e guarda na variável content. Isso traz o conteúdo como uma única string grandona (mesmo que tenha várias linhas).
    content = infile.read()
    # Fecha o arquivo depois de ler. Isso é importante pra liberar memória e recursos do sistema.
    infile.close()
    # O método .split() transforma a string em uma lista de palavras.
    wordList = content.split()
    print(content)
    print(wordList)
    # Retorna Quantidade de palavras (len(wordList)) e Quantidade de caracteres totais no texto (len(content)).
    return len(wordList), len(content)


# Caminho do arquivo que queremos abrir (O r é usado quando precisamos colocar um caminho de arquivo e não queremos inverter as barras "\"  para "/").
caminho = r"C:\Users\Ismael e Babi\Desktop\AULAS PYTHON BASICO\AULA 03\oi.txt"

# Chama a função readFile, passando o caminho como argumento. s valores retornados (número de palavras e caracteres) são salvos nas variáveis n_words e n_chars.
n_words, n_chars = readFile(caminho)

print(f"Número de palavras: {n_words}")
print(f"Número de caracteres: {n_chars}")
