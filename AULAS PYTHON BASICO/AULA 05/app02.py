# Calculo Fibonacci
def Fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return Fibonacci(n-1) + Fibonacci(n-2)


numero = int(
    input("Digite um número para calcular o n-ésimo termo de Fibonacci: "))

resultado = Fibonacci(numero)
print(f"O {numero}-ésimo termo de Fibonacci é {resultado}.")
