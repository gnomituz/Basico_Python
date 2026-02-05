# Projeto para imprimir o dia da semana de uma data
from tkinter import Tk, Button, Label, Entry
from tkinter.messagebox import showinfo
from time import strftime, strptime


def clicked():
    global entry
    date = entry.get()
    # lembrando que quando for digitar a data respeitar o formato(Jun 13, 2005)
    semana = strftime('%A', strptime(date, '%b %d, %Y'))
    showinfo(message='{} foi uma {}'.format(date, semana))


root = Tk()

label = Label(root, text="Digite uma data:")
label.grid(row=0, column=0)

entry = Entry(root)
entry.grid(row=0, column=1)

button = Button(root, text="Confirmar", command=clicked)
button.grid(row=1, column=0, columnspan=2)

root.mainloop()
