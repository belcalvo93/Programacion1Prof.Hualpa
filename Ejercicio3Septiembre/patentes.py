letras=list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
#Pedir patente
patente= input("Ingrese una patente (ej: 000AAA): ").upper()

#validar que la patente tenga 3 numeros y 3 letras
if len(patente) == 6 and patente[:3].isdigit()and patente[3:].isalpha():
    print("Patente valida")
    #patente[:3] toma los 3 primeros caracteres de la cadena
    #.isdigit() devuelve True si todos los caracteres son numeros

else:
    print("Patente invalida")
    exit()

while True:
    try: 
        #Try: se usa para intentar ejecutar un bloque de código que puede fallar,
        #y si falla, no se rompe el programa sino que pasa al bloque except.
        n=int(input("Ingrese un número (n): "))
        break

    except:
        print("Debe ingresar un numero entero")

contador = 0
patente_n= None 
encontrada= False
#None significa "nada, sin validar".
#Es el cajon vacio donde despues podes guardar algo

#Generar las patentes con bucles y buscar la enésima
for num in range(1000):
    for l1 in letras: #l1= primer letra 
        for l2 in letras: #l2= segunda letra
            for l3 in letras: #l3= tercer letra 
                if contador == n:
                    patente_n= f"{num:03d}{l1}{l2}{l3}" 
                    encontrada= True
                    break
                contador += 1
            if encontrada: break    
        if encontrada: break
    if encontrada: break
#{num:03d}
#num → es la variable con el número (ej: 7). 
#:03d → es la “receta” de cómo mostrar ese número.
#0 → rellena con ceros a la izquierda si falta espacio.
#3 → dice que el número debe ocupar 3 lugares.
#d → significa que es un número entero (decimal).
print("La enésima patente es:", patente_n)