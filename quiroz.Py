#como te llamas
print ("¿como te llamas?")
nombre = input ()
edad = int(input("¿cuantos años tienes?: "))

if edad >= 15:
  print ("okey, haremos un quiz")

  print ("¿cual es el edificio mas grande del mundo?")
  print (" A: bhor khalifa")
  print (" B: alcaldia")
  print (" C: quimbaya")

  respquiz = input().upper()
 
  while respquiz not in {"A", "B", "C"}:
    print("respuesta no valida.")
    respquiz = input("escribe A, B o C: ").upper() 

  if respquiz == ("A"):
    print("excelente")
  else:
    print ("pesimo")
   
else:
   print ("estas muy pequeño para el quiz")
 





