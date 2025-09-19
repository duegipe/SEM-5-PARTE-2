def ejer1():

      edad = int(input("ingrese una edad:"))
      if edad<18:
          print("No puedes votar, ni tener cargo politico ")
      elif edad<25:
           print("Puede votar")
           print("No puedes tener cargo politico")
      else:
           print("Puede votar.")
           print("Puedes ser canditado politico")
def ejer2():
   lado1 = int(input("Ingrese lado 1:"))
   lado2 = int(input("Ingrese lado 1:"))
   lado3 = int(input("Ingrese lado 1:"))
   
   if lado1== lado2 == lado3:
       print("Equilatero")
   elif lado1 == lado2 or lado2 == lado3:
        print("Isoceles")
   else:
        print("escaleno")
