# Programa utilizado para ver a data e horario atual
from tkinter import Tk, Button, Label
from tkinter.messagebox import showinfo
from time import strftime, localtime


def clicked():
    time = strftime('Dia: %d %b %Y\nHora: %H:%M:%S%p\n', localtime())
    showinfo(message=time)


root = Tk()

texto = Label(
    root, text="Clique no botão para imprimir a hora que está neste momento!", font=("Courier", 12))
texto.grid(row=0, column=1)

button = Button(root, text='Clique', command=clicked)
button.grid(row=1, column=0, columnspan=2)

root.mainloop()
