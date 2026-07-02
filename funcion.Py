#probar funciones
nombre = input ("Ingrese su nombre: ")
print ("Hola ", nombre, "quieres calcular el promedio de tus notas?")

respuesta = input ("Si o No:").upper()

while respuesta not in {"SI"}:
        print("respuesta no valida.")
        respuesta = input("escribe si o no: ").upper()
if respuesta == ("si").upper():
    num1 = input ("Ingrese su primera nota: ")
    num2 = input ("Ingrese su segunda nota: ")
    num3 = input ("Ingrese su tercera nota: ")
    def promedio():
        lista_notas = float(num1)+float(num2)+float(num3)
        lista_notas = lista_notas/3
        return lista_notas
    
    llamada = promedio()
    print ( f"{nombre}, el promedio de sus notas es: {llamada}" )
       
else: 
    print("okey, hasta luego")














