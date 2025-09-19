def ejer1():
      edad = int(input("ingrese una edad:"))
      if edad<18:
          print("menor de edad")
      elif edad<=64:
           print("adulto")
      else:

       print("adulto mayor")


def ejer2 ():
    an = int(input("Ingrese el año: "))
    
    if (an % 4 == 0 and an % 100 != 0) or an % 400 == 0:
        print("Es un año bisiesto")
    else:
        print("No es un año bisiesto")

    if an % 2 == 0:
        print("El año es par")
    else:
        print("El año es impar")

def ejer3():
     monto = float(input("Ingrese monto en soles: "))
    
     print("\n1. Dólares")
     print("2. Euros\n")
     opcion = int(input("Ingrese una opción: "))

     match opcion: 

       case 1: 
            print("Dólares:", monto / 3.75)
       case 2: 
            print("Euros:", monto / 4.5)
       case _:  
            print("Opción inválida")
def ejer4():
    print("Bienvenida al sistema de calculo de areas\n")
    print("1. cuadrado")
    print("2. rectangulo")
    print("3. triangulo")
    print("4. circulo\n")
    
    opcion = int(input("Ingrese una opcion: "))

    match opcion:
        case 1:
            lado = int(input("Ingrese una opcion: "))
            print("Area del cuadrado: ", lado*lado)
        case 2:
            bse = int(input("Ingrese la base:"))
            alt = int(input("Ingrese la altura:"))
            print("area del rectangulo: ", bse*alt)
        case 3:
            bse2 = int(input("Ingrese la base:"))
            alt2= int(input("Ingrese la altura:"))
            print("area del TRIANGULO: ", (bse*alt)/2)
        case 4:
            radio =float(input("ingrese la radio: "))
            print ("area del circulo: "), round((match.pi * radioo**2))
        case _:print("Ingrese invalida")

ejer4()