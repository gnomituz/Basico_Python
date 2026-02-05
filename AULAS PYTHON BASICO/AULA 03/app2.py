# Mesma função do que o codigo app01 da aula 03, mas está com uma forma de codigo diferente
def readFile(filename):
    try:
        with open(filename, "r", encoding="utf-8") as infile:
            content = infile.read()
            wordList = content.split()
            print(wordList)
            return len(wordList), len(content)
    except FileNotFoundError:
        print(f"Arquivo '{filename}' não foi encontrado.")
        return 0, 0


caminho = r"C:\Users\Ismael e Babi\Desktop\AULAS PYTHON BASICO\AULA 03\oi.txt"

n_words, n_chars = readFile(caminho)
print(f"Número de palavras: {n_words}")
print(f"Número de caracteres: {n_chars}")
