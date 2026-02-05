# Media Alunos

Aluno = input("Digite o nome do aluno que você quer ver a média:")


# Ismael notas e media
In1 = 10
In2 = 1
In3 = 0
In4 = 7
Imedia = (In1+In2+In3+In4)/4

# Luana notas e media
Ln1 = 4
Ln2 = 3
Ln3 = 2
Ln4 = 8
Lmedia = (Ln1+Ln2+Ln3+Ln4)/4


if Aluno == 'Ismael':
    print('A média do Aluno', Aluno, "é: ", Imedia)
elif Aluno == 'Luana':
    print('A média do Aluno', Aluno, "é: ", Lmedia)
else:
    print("O aluno não existe!")
