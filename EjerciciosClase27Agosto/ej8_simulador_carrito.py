nombre_cliente=str(input("Ingrese su nombre: "))
cantidad_productos=int(input("Ingrese la cantidad de productos: "))
total_compra=float(input("Ingrese el monto TOTAL de la compra: "))
medio_pago=str(input("Ingrese el modo de pago, efectivo / debito / credito / mercado pago: "))

descuento=0
recargo=0

if medio_pago.lower() == "efectivo":
    descuento= 0.15
elif medio_pago.lower() == "debito":
    descuento= 0.10
elif medio_pago.lower() == "credito":
    descuento=0.05
elif medio_pago.lower() == "mercado pago":
    if total_compra > 10000:
        descuento = 0.20

#Descuento extra comprando mas de 10 productos
if cantidad_productos > 10:
    descuento += 0.05

#Calcular importe final
importe_final = total_compra * (1 - descuento) * (1 + recargo)

#Mostrar resultados
print("---Resumen de la compra---")
print(f"Cliente: {nombre_cliente}")
print(f"Cantidad de productos: {cantidad_productos}")
print(f"Monto inicial: ${total_compra:.2f}")

if descuento > 0:
    print(f"Descuentos aplicados: {descuento*100:.0f}%")
if recargo > 0:
    print(f"Recargo aplicado: {recargo*100:.0f}%")
    
print(f"Importe final a pagar: ${importe_final:.2f}")
