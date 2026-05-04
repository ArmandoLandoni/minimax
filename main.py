import random

# "Configuracion"

tamanho_tablero = 8

turnos_para_escapar = 20

turnos_random = 3

profundidad_minimax = 3

simbolo_tablero = "."

simbolo_gato = "G"

simbolo_raton = "R"

# Direcciones (4 movimientos posibles)
direcciones = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

# Tablero

def crear_tablero():
    tablero = []
    for _ in range(tamanho_tablero):
        fila = []
        for _ in range(tamanho_tablero):
            fila.append(simbolo_tablero)
        tablero.append(fila)
    return tablero

def imprimir_tablero(tablero):
    for fila in tablero:
        print(" ".join(fila))
    print()

def dibujar_tablero(pos_gato, pos_raton):
    tablero = crear_tablero()

    fila_raton, col_raton = pos_raton
    fila_gato, col_gato = pos_gato

    tablero[fila_raton][col_raton] = simbolo_raton
    tablero[fila_gato][col_gato] = simbolo_gato

    imprimir_tablero(tablero)

# Posiciones iniciales

def posiciones_iniciales():
    pos_gato = (random.randint(0, tamanho_tablero - 1),
                random.randint(0, tamanho_tablero - 1))

    pos_raton = (random.randint(0, tamanho_tablero - 1),
                 random.randint(0, tamanho_tablero - 1))

    while pos_raton == pos_gato:
        pos_raton = (random.randint(0, tamanho_tablero - 1),
                     random.randint(0, tamanho_tablero - 1))

    return pos_gato, pos_raton

# Movimientos

def dentro_del_tablero(fila, columna):
    return 0 <= fila < tamanho_tablero and 0 <= columna < tamanho_tablero

def movimientos_posibles(posicion):
    fila_actual, columna_actual = posicion
    opciones = []

    for cambio_fila, cambio_columna in direcciones:
        fila_nueva = fila_actual + cambio_fila
        columna_nueva = columna_actual + cambio_columna

        if dentro_del_tablero(fila_nueva, columna_nueva):
            opciones.append((fila_nueva, columna_nueva))

    return opciones

# Distancia manhattan

def distancia_manhattan(pos1, pos2):
    fila1, col1 = pos1
    fila2, col2 = pos2
    return abs(fila1 - fila2) + abs(col1 - col2)

# Heuristica

def evaluar_estado(pos_gato, pos_raton):
   
    distancia = distancia_manhattan(pos_gato, pos_raton)
    return (distancia)

def puntaje_terminal(pos_gato, pos_raton, turnos_restantes):
    if pos_gato == pos_raton:
        return -10000  # gato gana

    if turnos_restantes <= 0:
        return 10000   # raton gana

    return None

# Minimax alpha-beta

def alpha_beta(pos_gato, pos_raton, turnos_restantes,
               profundidad, turno_del_raton, alpha, beta):

    terminal = puntaje_terminal(pos_gato, pos_raton, turnos_restantes)
    if terminal is not None:
        return terminal

    if profundidad == 0:
        return evaluar_estado(pos_gato, pos_raton)

    if turno_del_raton:
        mejor = -999999

        for mov in movimientos_posibles(pos_raton):
            valor = alpha_beta(pos_gato, mov,
                               turnos_restantes,
                               profundidad - 1,
                               False, alpha, beta)

            if valor > mejor:
                mejor = valor

            if mejor > alpha:
                alpha = mejor

            if beta <= alpha:
                break

        return mejor

    else:
        mejor = 999999

        for mov in movimientos_posibles(pos_gato):
            valor = alpha_beta(mov, pos_raton,
                               turnos_restantes - 1,
                               profundidad - 1,
                               True, alpha, beta)

            if valor < mejor:
                mejor = valor

            if mejor < beta:
                beta = mejor

            if beta <= alpha:
                break

        return mejor

# Movimiento inteligente

def elegir_movimiento_raton(pos_gato, pos_raton, turnos_restantes):
    mejor_mov = None
    mejor_val = -999999

    for mov in movimientos_posibles(pos_raton):
        valor = alpha_beta(pos_gato, mov,
                           turnos_restantes,
                           profundidad_minimax,
                           False, -999999, 999999)

        if valor > mejor_val:
            mejor_val = valor
            mejor_mov = mov

    return mejor_mov, mejor_val

def elegir_movimiento_gato(pos_gato, pos_raton, turnos_restantes):
    mejor_mov = None
    mejor_val = 999999

    for mov in movimientos_posibles(pos_gato):
        valor = alpha_beta(mov, pos_raton,
                           turnos_restantes - 1,
                           profundidad_minimax,
                           True, -999999, 999999)

        if valor < mejor_val:
            mejor_val = valor
            mejor_mov = mov

    return mejor_mov, mejor_val

# Main

def main():
    pos_gato, pos_raton = posiciones_iniciales()
    turnos_restantes = turnos_para_escapar
    turno = 0

    print("Tablero inicial:")
    dibujar_tablero(pos_gato, pos_raton)

    while turnos_restantes > 0:
        turno += 1

        # Raton
        if turno <= turnos_random:
            pos_raton = random.choice(movimientos_posibles(pos_raton))
        else:
            pos_raton, _ = elegir_movimiento_raton(pos_gato, pos_raton, turnos_restantes)

        if pos_raton == pos_gato:
            print("Tablero final:")
            dibujar_tablero(pos_gato, pos_raton)
            print("🐱 El gato atrapo al raton!")
            return

        # Gato
        if turno <= turnos_random:
            pos_gato = random.choice(movimientos_posibles(pos_gato))
        else:
            pos_gato, _ = elegir_movimiento_gato(pos_gato, pos_raton, turnos_restantes)

        if pos_gato == pos_raton:
            print("Tablero final:")
            dibujar_tablero(pos_gato, pos_raton)
            print("🐱 El gato atrapo al raton!")
            return

        turnos_restantes -= 1
        print("Turnos restantes:", turnos_restantes)
        dibujar_tablero(pos_gato, pos_raton)

    print("Tablero final:")
    dibujar_tablero(pos_gato, pos_raton)
    print("🐭 El raton escapo!")

main()