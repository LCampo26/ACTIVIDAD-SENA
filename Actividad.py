import sys
Nombre1 = input("Cual es su primer nombre? ")
if Nombre1.isalpha():
    print("información invalida. No se permiten numeros.")
    sys.exit()
Nombre2 = input("Cual es su segundo nombre? ")
if Nombre2.isalpha():
    print("información invalida. No se permiten numeros.")
    sys.exit()
Apellido1 = input("Cual es su primer apellido? ")
if Apellido1.isalpha():
    print("información invalida. No se permiten numeros.")
    sys.exit()
Apellido2 = input("Cual es su segundo apellido? ")
if Apellido2.isalpha():
    print("información invalida. No se permiten numeros.")
    sys.exit()
Edad = int(input("Cual es su edad? "))
if Edad < 0:
    print("información invalida. Usted no puede tener una edad menor a 0.")
Año_de_nacimiento = int(input("Cual es su año de nacimiento? "))
if Año_de_nacimiento > 2026:
    print("información invalida. Usted no pudó haber nacido despues del año actual (2026).")
    sys.exit()
elif Edad-2025 == Año_de_nacimiento:
    print("Nombre: " Nombre1 , " " , Nombre2 , " " , Apellido1 , " " , Apellido2)
    print("Edad: " Edad)
    print("Año de nacimiento: " Año_de_nacimiento)
else:
    print("información invalida. Su año de nacimiento no corresponde a su edad")
    sys.exit()
