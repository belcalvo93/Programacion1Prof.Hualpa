import random
#Crear tablero 5x5 para el agua 
tablero=[[0,0,0,0,0],
        [0,0,0,0,0],
        [0,0,0,0,0],
        [0,0,0,0,0],
        [0,0,0,0,0]]

#Pedir al usuario que ingrese los barcos 
max_barcos=5
contador=0
print("Ingrese las coordenadas de sus 5 barcos")
while contador < max_barcos:
    print(f"Barco numero {contador + 1}")
    try:
        fila = int(input("Ingrese fila (0-4): "))
        columna = int(input("Ingrse columna (0-4): "))
        if 0 <= fila < 5 and 0<= columna < 5:
            if tablero[fila][columna] == 0:
                tablero[fila][columna] = 1
                contador +=1
                print(" ")
            else:
                print("Ya hay un barco en esa posición. Intente de nuevo")
        else:
            print("Coordenadas fuera de rango, intente de nuevo") 
    except ValueError:
        print("Entrada inválida. Por favor ingrese números enteros.")       

#Crear tablero para la computadora y colocar los barcos aleatoriamente
tablero_computadora=[[0]*5 for _ in range(5)]
colocados=0
while colocados < max_barcos:
    fila = random.randint(0,4)
    columna = random.randint(0,4)
    if tablero_computadora[fila][columna] == 0:
        tablero_computadora[fila][columna] = 1
        colocados += 1

#Tablero visible para el usuario (disparos)
tablero_jugador = [[" "]*5 for _ in range(5)]
#Tablero visible de la computadora (disparos)
tablero_computadora_visible = [[" "]*5 for _ in range(5)]

#variables de barcos hundidos
barcos_jugador_hundidos=0
barcos_computadora_hundidos=0

#Mostrar tablero (simple)
def mostrar_tablero(tablero):
    for fila in tablero:
        print(" ".join(str(x) for x in fila))

#Juego por turnos
turno=0 # 0= jugador, 1= computadora

while barcos_jugador_hundidos < max_barcos and barcos_computadora_hundidos < max_barcos:
    if turno == 0:
        #turno del jugador
        print("Es tu turno. Tablero de disparos")
        mostrar_tablero(tablero_jugador)
        print(f"Barcos hundidos - Jugador: {barcos_jugador_hundidos} / Computadora: {barcos_computadora_hundidos}")
        print("HORA DE DISPARAR! Ingrese las coordenadas:")
        try:
            fila=int(input("Ingrese fila (0-4):"))
            columna=int(input("Ingrse columna (0-4):"))
            if 0<=fila <5 and 0<= columna <5:
                if tablero_jugador[fila][columna] == " ":
                    if tablero_computadora[fila][columna] == 1:
                        print("¡Acierto!")
                        tablero_jugador[fila][columna] = "X"
                        barcos_computadora_hundidos +=1
                    else:
                        print("¡Agua!")
                        tablero_jugador[fila][columna]= "O"
                    turno = 1 #Cambia el turno a la computadora
                else:
                    print("Ya disparaste ahi, intenta de nuevo.")
            else:
                print("Coordenadas fuera de rango, intente denuevo")
        except ValueError:
            print("Entrada inválida. Por favor ingrese numeros enteros.")
    else:
        #turno de la computadora
        print("Turno de la computadora")
        tiro_valido = False
        while not tiro_valido:
            fila = random.randint(0, 4)
            columna = random.randint(0, 4)
            if tablero_computadora_visible[fila][columna] == " ":
                tiro_valido = True
                if tablero[fila][columna] == 1:
                    print(f"La computadora acertó en ({fila}, {columna}) !")
                    tablero_computadora_visible[fila][columna] = "X"
                    barcos_jugador_hundidos += 1
                else:
                    print(f"La computadora disparo en ({fila}, {columna}) y falló")
                    tablero_computadora_visible[fila][columna] = "O"
                turno = 0  #Cambia el turno al jugador 
        print("Tu tablero visible para la computadora: ")
        mostrar_tablero(tablero_computadora_visible)
        print(f"barcos hundidos - Jugador: {barcos_jugador_hundidos} / Computadora: {barcos_computadora_hundidos}")

#Fin del juego
if barcos_computadora_hundidos == max_barcos:
    print("Victoria! Has hundido todos los barcos del enemigo")
else:
    print("Derrota! La computadora ha hundido todos tus barcos")