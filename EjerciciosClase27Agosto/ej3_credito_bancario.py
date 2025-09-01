nombre= str(input("Ingrese su nombre completo: "))
cuit=str(input("Ingrese su CUIT/CUIL (sin guiones y sin espacios): ")).strip()
if len(cuit)==11:
    cuit_valido=True
else:
    cuit_valido=False
ingresos=int(input("Ingrese sus ingresos: "))
antiguedad=int(input("Ingrese sus años de antiguedad laboral"))
historial=str(input("Ingrese su historial (bueno / regular/ malo)")).strip().lower()

if historial == "malo":
    credito= "Credito rechazado"
elif ingresos < 200000:
    credito= "Credito rechazado"
elif ingresos >= 200000 and antiguedad < 2:
    credito= "Solo puede perdir hasta $500.000"
else: 
    if historial == "regular":
        credito="Puede pedir hasta $1.000.000"
    elif historial == "bueno":
        credito= "Puede perdir hasta $3.000.000"
    else:
        credito= "Historial invalido"

#Mostrar resultados
print(f"Cliente: {nombre.title()}")
print(f"CUIT/CUIL: {cuit}")
print(f"Ingresos: ${ingresos}")
print(f"Antiguedad: {antiguedad} años")
print(f"Historial: {historial}")
print(f"Resultado: {credito}")