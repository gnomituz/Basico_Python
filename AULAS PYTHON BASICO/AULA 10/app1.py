# Utilizando iterfaces graficas em Python
from tkinter import Tk, Label, PhotoImage, TOP, BOTTOM

root = Tk()
photo = PhotoImage(file='stan.gif').subsample(1)
hello = Label(master=root, text="Hello World!", font=("Courier", 18))
Stan = Label(master=root, image=photo, width=750, height=500)

hello.pack(side=TOP)
Stan.pack(side=BOTTOM)
root.mainloop()
