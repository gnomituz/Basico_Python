# Divisão de categoria

Idade = input("Digite a sua idade: ")


Idade = int(Idade)

if Idade >= 0 and Idade <= 3:
    print("Você está na categoria De Bebes")
elif Idade >= 4 and Idade <= 10:
    print("Você está na categoria de Crianças")
elif Idade >= 11 and Idade <= 17:
    print("Você está na categoria Juvenil")
else:
    print("Você está na categoria de Adultos")
