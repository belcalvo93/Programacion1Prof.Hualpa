from colorama import Fore, Style
#Datos del alumno
nombre=str(input("Ingrese su nombre completo: "))
legajo=int(input("Ingrese su numero de legajo: "))

#Ingreso de notas
print("Ingrese 3 notas (entre 0 y 10) para calcula el promedio")
nota1=int(input("Nota 1: "))
nota2=int(input("Nota 2: "))
nota3=int(input("Nota 3: "))

if nota1 < 4  or nota2 <4 or nota3<4:
    calificacion="Desaprobado"
    color = Fore.RED  
else:
    promedio = (nota1 + nota2 + nota3)/3 #Calcular promedio
    if promedio < 6:
        calificacion="Desaprobado"
        color = Fore.RED
    elif 6 <= promedio < 8:
        calificacion= "Aprobado con final"
        color = Fore.YELLOW
    else:
        calificacion= "Promocionado"
        color = Fore.GREEN

#Mostrar resultados con colores
print("---RESULTADO---")
print(f"Alumno: {nombre.title()} - Legajo: {legajo}")
if "promedio" in locals():
    print(f"Promedio: {promedio:.2f}")
print(color + f"Estado académico {calificacion}" + Style.RESET_ALL)

