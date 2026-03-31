# definir constantes

VACIA   = 0
RATON   = 1
GATO    = 2

# emojis para mostrar el tablero
ICONOS = {
    VACIA : "· ",
    RATON : "🐭",
    GATO  : "🐱"
}


# cantidad maxima de turnos

MAX_TURNOS = 30

# matriz para el tablero

FILAS = 7
COLUMNAS= 7

tablero = []
for f in range(FILAS):
    fila = []
    for c in range(COLUMNAS):
        fila.append(VACIA)
    tablero.append(fila)

# posicion inicial del gato y raton

posicion_gato = (0, 0) #esquina superior izquierda
posicion_raton = (6, 6) #esquina inferior derecha

# incertar gato en el tablero

fila_gato, columna_gato = posicion_gato
tablero[fila_gato][columna_gato] = GATO

#incertar raton en el tablero

fila_raton, columna_raton = posicion_raton
tablero[fila_raton][columna_raton]= RATON

# funcion para visualizar el tablero

def mostrar_tablero():
    print()
    print("   TABLERO - GATO 🐱 vs RATÓN 🐭")
    print()
    

    for f in range(FILAS):
        for c in range(COLUMNAS):
            celda = tablero[f][c]
            print(f" {ICONOS[celda]} ", end="")
        print()
    

# funcion pra mover al gato

def mover_gato(tecla):
    global posicion_gato

    fila_actual, columna_actual = posicion_gato

    if tecla == "w":
        nueva_fila = fila_actual - 1
        nueva_columna = columna_actual
    elif tecla == "s":
        nueva_fila = fila_actual + 1
        nueva_columna = columna_actual
    elif tecla == "a":
        nueva_fila = fila_actual
        nueva_columna = columna_actual - 1
    elif tecla == "d":
        nueva_fila = fila_actual
        nueva_columna = columna_actual + 1
    else:
        print("Tecla invalida. Usa W/A/S/D")
        return False

    # verificar que el movimento este dentro del tablero

    if nueva_fila < 0 or nueva_fila >= FILAS or nueva_columna < 0 or nueva_columna >= COLUMNAS:
        print("No puedes salir del tablero")
        return False
    
    # verificar si el gato atrapo al raton

    if (nueva_fila, nueva_columna) == posicion_raton:
        print("EL GATO ATRAPO AL RATON!!!")

        # limpiar posicion anterior
        tablero [fila_actual][columna_actual] = VACIA
        # mover gato a la posicion del raton
        tablero [nueva_fila][nueva_columna] = GATO
        posicion_gato = (nueva_fila, nueva_columna)
        return "Ganaste"
    
    # mover al gato

    tablero[fila_actual][columna_actual] = VACIA #limpiar posicion anterior
    tablero[nueva_fila] [nueva_columna] = GATO #colocar en nueva posicion
    posicion_gato = (nueva_fila, nueva_columna) #actualizar posicion

    return True


# calcular distancia

def distancia_manhattan(pos1, pos2):
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

# ver movimientos posibles

def obtener_movimientos_validos(pos):
    fila, columna = pos
    movimientos = []

    direcciones = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for f, c in direcciones:
        nueva_fila = fila + f
        nueva_columna = columna + c

        if 0 <= nueva_fila < FILAS and 0 <= nueva_columna < COLUMNAS:
            movimientos.append((nueva_fila, nueva_columna))

    return movimientos

#minimax

def minimax (pos_gato, pos_raton, profundidad, es_turno_gato):
    if profundidad == 0 or pos_gato == pos_raton:
        return distancia_manhattan(pos_gato, pos_raton)
    
    if es_turno_gato:
        min_eval = float("inf")

        for nuevo_pos_gato in obtener_movimientos_validos(pos_gato):
            evaluacion = minimax(nuevo_pos_gato, pos_raton, profundidad - 1, False)
            min_eval = min(min_eval, evaluacion)

        return min_eval
    
    else:
        max_eval = float("-inf")

        for nuevo_pos_raton in obtener_movimientos_validos(pos_raton):
            evaluacion = minimax(pos_gato, nuevo_pos_raton, profundidad -1, True)
            max_eval = max(max_eval, evaluacion)

        return max_eval

#turno raton

def mover_raton_ia():
    global posicion_raton

    mejor_movimiento = None
    mejor_valor = float("-inf")
    profundidad = 3 

    for nuevo_pos in obtener_movimientos_validos(posicion_raton):
        valor = minimax(posicion_gato, nuevo_pos, profundidad - 1, True)

        if valor > mejor_valor:
            mejor_valor = valor
            mejor_movimiento = nuevo_pos

    if mejor_movimiento:
        fila_actual, columna_actual = posicion_raton
        nueva_fila, nueva_columna = mejor_movimiento

        tablero[fila_actual][columna_actual] = VACIA
        tablero[nueva_fila][nueva_columna] = RATON
        posicion_raton = (nueva_fila, nueva_columna)

        distancia_actual = distancia_manhattan(posicion_gato, posicion_raton)


# bucle del juego

turnos = 0

while turnos < MAX_TURNOS:
    mostrar_tablero()
    print(f"Turno {turnos + 1}/{MAX_TURNOS}")
    print("Mueve al gato con W/A/S/D para intentar atrapar al raton")

    movimiento = input("Tu movimiento: ").lower()

    resultado = mover_gato(movimiento)

    if resultado == "Ganaste":
        mostrar_tablero()
        print("Ganaste!!! El gato atrapo al raton")
        break
    elif resultado:
        mover_raton_ia()
        turnos+=1

    if turnos >= MAX_TURNOS:
        mostrar_tablero()
        print("Se acabaron los turnos. El raton escapo!!")