# Recursão fazendo uma aplicação que retorna o fatorial de um numero inteiro
def fat(n):  # Definição da função, função "fat" com parametro "n"
    if n == 0:  # Caso o número que o usuario digitar for 0, o programa vai retornar 1
        return 1
    else:  # Caso contrario vamos fazer o fatorial do numero
        res = n * fat(n-1)
        return res

# input(fat(4)) #Podemos também trazer no codigo o numero que queremos fatoriar


numero = int(input("Digite um número inteiro para calcular o fatorial: "))

if numero < 0:
    print("Não é possível calcular fatorial de número negativo.")
else:
    resultado = fat(numero)
    print(f"O fatorial de {numero} é {resultado}.")
