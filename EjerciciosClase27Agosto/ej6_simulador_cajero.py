#Datos del usuario
nombre=str(input("Ingrese su nombre: "))
pin_correcto=23257

#Validacion PIN
intentos= 0
while intentos < 3:
    pin=int(input("Ingrese su numero de PIN: "))
    if pin == pin_correcto:
        break
    intentos +=1
else:
    print("Intentos agotados. No puede acceder al cajero")
    exit()  

#Saldo inicial
saldo_inicial=float(500000)

#Retirar dinero

while True:
    monto = (input("Ingrese el monto a retirar o 'cancelar' para salir: "))
    if monto.lower() == "cancelar":
        print("Transacción cancelada")
        break

    monto=float(monto) 

    if monto % 1000 != 0:
        print("El monto debe ser multiplo de 1000")
        continue

    if monto > saldo_inicial:
        print("Fondos insuficientes")
        continue

#Si el retiro es mas de 20.000

    if monto > 20000:
        comision = monto*0.02 #comision del 2%
        monto_total = monto + comision
        if monto_total > saldo_inicial:
            print("No alcanza el saldo para cubrir monto + comision")
            continue
        saldo_inicial -= monto_total
        print(f"Se aplico una comision del 2% (${comision:.2f})")
    else:
        saldo_inicial -= monto
    print(f"Retiro exitoso. Saldo actual: ${saldo_inicial:.2f}")    
