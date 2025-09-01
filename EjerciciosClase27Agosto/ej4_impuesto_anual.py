nombre=str(input("Ingrese su nombre completo: "))
edad=int(input("Ingrese su edad: "))
ingresos_anuales=float(input("Escriba sus ingresos anuales: "))

if ingresos_anuales < 500000:
    #No paga impuesto anual
    impuesto= 0
elif ingresos_anuales >= 500000 and ingresos_anuales < 2000000:
    impuesto = ingresos_anuales * 0.10
elif ingresos_anuales >= 2000000 and ingresos_anuales < 5000000:
    impuesto = ingresos_anuales * 0.20
else: # ingresos_anuales >= 5000000
    impuesto = ingresos_anuales * 0.35

impuesto_final=impuesto
#Aplicar descuento si es mayor de 65 años    
if edad > 65 and impuesto > 0:
    #descuento del 50%"
    impuesto_final= impuesto / 2

#Mostrar resultados
print("---RESULTADO---")
print(f"Nombre: {nombre.title()}")
print(f"Edad: {edad} años")
print(f"Ingresos anuales: $ {ingresos_anuales:,.2f}")    
print(f"Impuesto anual a pagar: ${impuesto_final:,.2f}")