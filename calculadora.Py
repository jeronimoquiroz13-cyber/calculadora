import tkinter as tk 
  

ventana = tk.Tk ()
ventana.title ("mundo")
ventana.geometry("300x300")
ventana.configure(bg="#425E53")

frame= tk.Frame(ventana, bg="#425E53")
frame.place(relx=0.5, rely=0.5, anchor="center")

num1_label = tk.Label(frame, 
                      bg="#425E53", 
                      fg="white",
                      font=("times new roman", 30),
                      text="agrega el primer digito")
num1_label.grid(row=1, column=0, columnspan=4 )

num1 = tk.Entry(frame, 
                 bg="#3CA891", 
                 fg="white",
                 insertbackground="white",
                 width=70,
                 font=("times new roman", 15))
num1.grid(row=2, column=0, columnspan=4)

num2_label = tk.Label(frame, 
                       bg="#425E53", 
                       fg="white",
                      font=("times new roman", 30),
                      text="agrega el segundo digito")
num2_label.grid(row=3, column=0, columnspan=4)

num2 = tk.Entry(frame,
                bg="#3CA891",
                fg="white", 
                insertbackground="white",
                width=70,
                font=("times new roman", 15))

num2.grid(row=4, column=0, columnspan=4)



result_suma = tk.Label(frame,
                        bg="#425E53", 
                        fg="white",
                        text="", font=("times new roman", 30))
result_suma.grid(row=5, column=0, columnspan=4 )

result_resta = tk.Label(frame,
                         bg="#425E53", 
                         fg="white",
                         text="", font=("times new roman", 30))
result_resta.grid(row=5, column=0, columnspan=4 )

result_multiplicacion = tk.Label(frame, 
                                  bg="#425E53", 
                                  fg="white",
                                 text="", font=("times new roman", 30))
result_multiplicacion.grid(row=5, column=0, columnspan=4 )

result_division = tk.Label(frame,
                            bg="#425E53",
                            fg="white",
                            text="", font=("times new roman", 30))
result_division.grid(row=5, column=0, columnspan=4)

result_reiniciar= tk.Label(frame,
                            bg="#425E53",
                            fg="white",
                            text="", font=("times new roman", 30))
result_reiniciar.grid(row=5, column=0, columnspan=4)

result_bug = tk.Label(frame,
                            bg="#425E53",
                            fg="white",
                            text="", font=("times new roman", 30))
result_bug.grid(row=7, column=0, columnspan=4)

def sumar():
    num1_usuario = int(num1.get())
    num2_usuario = int(num2.get())
    suma = num1_usuario + num2_usuario
    result_suma.config(text=f"el resultado de la suma es: {suma}")
    return result_suma.config

def restar():
    num1_usuario = int(num1.get())
    num2_usuario = int(num2.get())
    resta = num1_usuario - num2_usuario
    result_resta.config(text=f"el resultado de la resta es: {resta}")
    return result_resta.config

def multiplicar():
    num1_usuario = int(num1.get())
    num2_usuario = int(num2.get())
    producto = num1_usuario * num2_usuario
    result_multiplicacion.config(text=f"el resultado de la multiplicación es: {producto}")
    return result_multiplicacion.config

def dividir():
    num1_usuario = int(num1.get())
    num2_usuario = int(num2.get())
    division = num1_usuario / num2_usuario
    result_division.config(text=f"el resultado de la división es: {division}")
    return result_division.config
  
def reiniciar():
   num1.delete(0, tk.END)
   num2.delete(0, tk.END)   
   result_suma.config(text="")
   result_resta.config(text="")
   result_multiplicacion.config(text="")
   result_division.config(text="")
   

sumar = tk.Button(frame, 
                  bg="#3CA891", 
                  fg="white",
                  font=("times new roman", 30),
                  text="sumar", command=sumar)
sumar.grid(row=6, column=0, padx=5)
 
resta = tk.Button(frame, 
                   bg="#3CA891", 
                   fg="white",
                   font=("times new roman", 30),
                   text="restar", command=restar)
resta.grid(row=6, column=1, padx=5)

multiplicacion = tk.Button(frame,
                            bg="#3CA891", 
                            fg="white",
                            font=("times new roman", 30),
                            text="multiplicar", command=multiplicar)
multiplicacion.grid(row=6, column=2,padx=5)

division = tk.Button(frame,
                      bg="#3CA891", 
                      fg="white",
                      font=("times new roman", 30),
                      text="dividir", command=dividir)
division.grid(row=6, column=3, padx=5)

reinicio = tk.Button(frame,
                      bg="#3CA891", 
                      fg="white",
                      font=("times new roman", 30),
                      text="reiniciar", command=reiniciar)
reinicio.grid(row=8, column=0, columnspan=4)

ventana.mainloop()