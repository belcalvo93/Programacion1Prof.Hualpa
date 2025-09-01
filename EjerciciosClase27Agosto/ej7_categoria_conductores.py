#Ingreso de datos
nombre=str(input("Ingrese su nombre completo: ")).strip()
edad=int(input("Ingrese su edad: "))
exp_conduciendo=int(input("Ingrese su experiencia conduciendo (cantidad en años): "))

if edad < 18:
    print("Usted no puede conducir")
elif edad >= 18 and exp_conduciendo < 1:
    categoria= "Principiante"
elif edad >= 21 and 1<= exp_conduciendo <= 5:
    categoria= "Conductor intermedio"
elif edad >= 30 and exp_conduciendo > 10:
    categoria="Conductor profesional"
else:
    categoria="Conductor estándar"

print(f"Usted es {nombre.title()}, de {edad} años, su categoria de conductor es {categoria}")    