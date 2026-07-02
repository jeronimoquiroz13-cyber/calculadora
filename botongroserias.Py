import tkinter as tk
import random

palabras = ("mlp", "hp", "te odio","no massss")

def click():
    palabra = random.choice(palabras)
    etiqueta.config(text=palabra)

ventana = tk.Tk()
ventana.title("pum")
ventana.geometry("300x300")

etiqueta = tk.Label(ventana,
                         text="click",
                         font=("times new roman", 30))

etiqueta.grid(row=9, column=0)

m = tk.PhotoImage(file="imagen.png")
m = m.subsample(2, 2)
boton = tk.Button(ventana,
                       image=m,              
                     command=click,
                      bd=0,
                       highlightthickness=0,
                       activebackground=ventana["bg"],
                       bg=ventana["bg"],
                       cursor="hand2")
boton.grid(row=10, column=0)

ventana.mainloop()