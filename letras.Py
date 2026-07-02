import tkinter as tk
#pip install tkinter

letra = "a" 
letra2 = "a"
letra3 = "a"
letra4 = "a"
letra5 = "a"
letra6 = "a"
letra7 = "a"

def click (): 
    global letra
    letra = chr(ord(letra) + 1)
    etiqueta.config (text=letra)

def click2 (): 
    global letra2
    letra2 = chr(ord(letra2) + 1)
    etiqueta2.config (text=letra2)

def click3 (): 
    global letra3
    letra3 = chr(ord(letra3) + 1)
    etiqueta3.config (text=letra3)

def click4 (): 
    global letra4
    letra4 = chr(ord(letra4) + 1)
    etiqueta4.config (text=letra4)

def click5 (): 
    global letra5
    letra5 = chr(ord(letra5) + 1)
    etiqueta5.config (text=letra5)

def click6 (): 
    global letra6
    letra6 = chr(ord(letra6) + 1)
    etiqueta6.config (text=letra6)

def click7 (): 
    global letra7
    letra7 = chr(ord(letra7) + 1)
    etiqueta7.config (text=letra7)

ventana = tk.Tk()
ventana.title("letritas")
ventana.geometry("400x400")
ventana.config(bg="skyblue")

etiqueta = tk.Label(ventana,
                    text=letra,
                    font=("times new roman", 40),
                    bg="skyblue",
                    fg="white",
                    )

etiqueta2 = tk.Label(ventana,
                    text=letra2,
                    font=("times new roman", 40),
                    bg="skyblue",
                    fg="white",
                    )

etiqueta3 = tk.Label(ventana,
                    text=letra3,
                    font=("times new roman", 40),
                    bg="skyblue",
                    fg="white",
                    )

etiqueta4 = tk.Label(ventana,
                    text=letra4,
                    font=("times new roman", 40),
                    bg="skyblue",
                    fg="white",
)

etiqueta5 = tk.Label(ventana,
                    text=letra5,
                    font=("times new roman", 40),
                    bg="skyblue",
                    fg="white",
                    )

etiqueta6 = tk.Label(ventana,
                    text=letra6,
                    font=("times new roman", 40),
                    bg="skyblue",
                    fg="white",
)

etiqueta7 = tk.Label(ventana,
                    text=letra7,
                    font=("times new roman", 40),
                    bg="skyblue",
                    fg="white",
                    )
 
boton = tk.Button(ventana,
                  text="click",
                    font=("times new roman", 30),
                    bg="skyblue",
                    fg="white",
                    command=click
)

boton2 = tk.Button(ventana,
                  text="click",
                    font=("times new roman", 30),
                    bg="skyblue",
                    fg="white",
                    command=click2
)

boton3 = tk.Button(ventana,
                  text="click",
                    font=("times new roman", 30),
                    bg="skyblue",
                    fg="white",
                    command=click3
)

boton4 = tk.Button(ventana,
                  text="click",
                    font=("times new roman", 30),
                    bg="skyblue",
                    fg="white",
                    command=click4
)


boton5 = tk.Button(ventana,
                    text="click",
                        font=("times new roman", 30),
                        bg="skyblue",
                        fg="white",
                        command=click5
    )

boton6 = tk.Button(ventana,
                    text="click",
                        font=("times new roman", 30),
                        bg="skyblue",
                        fg="white",
                        command=click6
    )

boton7 = tk.Button(ventana,
                    text="click",
                        font=("times new roman", 30),
                        bg="skyblue",
                        fg="white",
                        command=click7
    )

etiqueta.grid(row=10, column=0,padx=80)
etiqueta2.grid(row=10, column=2,padx=80)
etiqueta3.grid(row=10, column=4,padx=80)
etiqueta4.grid(row=10, column=8,padx=80)
etiqueta5.grid(row=10, column=10,padx=80)
etiqueta6.grid(row=10, column=12,padx=80)
etiqueta7.grid(row=10, column=14,padx=80)

boton.grid(row=20, column=0,)
boton2.grid(row=20, column=2,)
boton3.grid(row=20, column=4,)
boton4.grid(row=20, column=8,)
boton5.grid(row=20, column=10,)
boton6.grid(row=20, column=12,)
boton7.grid(row=20, column=14,)

ventana.mainloop()