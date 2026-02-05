# Escrevendo no arquivo
# Com o 'w'(linha 4), o arquivo apaga o que estava escrito anteriormente e adiciona o que você escreveu depois
caminho = r"C:\Users\Ismael e Babi\Desktop\AULAS PYTHON BASICO\AULA 03\oi.txt"
with open(caminho, "w", encoding="utf-8") as arquivo:
    arquivo.write("Olá, Ismael!\n")
    arquivo.write("Olá mundo.\n")
print("Arquivo escrito com sucesso!")

# Com o 'a'(linha 10), o texto é adicionado ao arquivo já existente
with open(caminho, "a", encoding="utf-8") as arquivo:
    arquivo.write("Testeeeee!\n")
    arquivo.write("Hello World!\n")
print("Arquivo editado com sucesso!")


with open(caminho, "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()
print(conteudo)
