import tkinter as tk 
  

ventana = tk.Tk ()
ventana.title ("mundo")
ventana.geometry("300x300")

etiqueta = tk.Label(ventana, text="¿cual es tu genero?")
etiqueta.grid(row=0, column=0)

genero = tk.Entry(ventana)
genero.grid(row=10, column=0)

peso_label = tk.Label(ventana, text="¿cuanto pesas?")
peso_label.grid(row=20, column=0)

peso = tk.Entry(ventana)
peso.grid(row=30, column=0)



resultado = tk.Label(ventana, text="", font=("arial", 10))
resultado.grid(row=40, column=0 )

def comprobar():
    genero_usuario = genero.get().lower()
    peso_usuario = float(peso.get())

    if genero_usuario == "hombre" and peso_usuario >= 80:
        resultado.config(text="estas gordo")
    elif genero_usuario == "mujer" and peso_usuario >= 60:
        resultado.config(text="Estas gorda")
    else:
        resultado.config(text="estas bien de peso")


boton = tk.Button(ventana, text="comprobar", command=comprobar)
boton.grid(row=50, column=0)
 
ventana.mainloop() 