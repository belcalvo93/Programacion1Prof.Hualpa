#Sistema de Becas
#Ingreso de datos
nombre=str(input("Ingrese su nombre completo: "))
edad=int(input("Ingrese su edad: "))
promedio=float(input("Ingrese su promedio: "))
#Validar promedio
if promedio < 0 or promedio > 10:
    promedio_valido = False
    print("El numero ingresado es inválido")
else:
    promedio_valido = True

ingresos=int(input("Ingrese sus ingresos:"))

#Evaluar beca
if promedio < 6:
    resultado = "Rechazado"
else:
    if ingresos < 300000:
        resultado= "Beca completa"
    elif ingresos <= 600000:
        resultado= "Media beca"
    else:
        resultado= "Rechazado"

#Mostrar el resultado por pantalla
print(f"Nombre: {nombre.title()}")
print(f"Edad: {edad} años")
print(f"Promedio: {promedio}")
print(f"Ingresos: ${ingresos}")
print(f"Resultado: {resultado}")