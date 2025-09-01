#Ingreso de datos
nombre=str(input("Ingrese nombre completo: ")).lower()
dni=(input("Ingrese su DNI (sin puntos): "))
#Validar DNI
if len(dni) == 7 or len (dni) ==8:
    dni_valido = True
else:
    dni_valido = False

edad=int(input("Ingrese su edad: ")) #Se convierte la edad en entero
obra_social=str(input("Tiene obra social? (s/n): ")).strip().lower() # quitar espacios y convertir a minúsculas ("s" o "n")
#Validar obra social
if obra_social == "s" or obra_social == "n":
    oS_valida= True
else:
    oS_valida= False
    print("Obra social invalida. Debe ser s o n")

prioridad=int(input("Ingrese prioridad medica (1= emergencia, 2=urgencia, 3=control): "))


if prioridad in (1, 2, 3):
    if prioridad == 1:
        turno = "Asignado a guardia directamente"

    elif prioridad == 2:
        if obra_social=="s":
            turno="Turno en menos de 24 hs"
        elif obra_social == "n":
            turno="Turno en 48 hs"
        else:
            turno= "Opción de obra social incorrecta"

    elif prioridad == 3:
        if edad > 65:
            turno = "Turno preferencial en 72 hs"
        else:
            turno="Turno normal en 7 dias"
else:
    turno = "Prioridad inválida"
    print("Ese numero no existe en la prioridad medica")

#Mostrar resultado por pantalla
print(f"Paciente: {nombre.title()}")
print(f"DNI: {dni}")
print(f"Edad: {edad}")
print(f"Prioridad: {prioridad}")
print(f"Turno asignado: {turno}")