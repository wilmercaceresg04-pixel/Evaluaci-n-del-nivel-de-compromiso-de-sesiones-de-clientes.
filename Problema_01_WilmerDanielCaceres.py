
# -----------------------------------------------------------
# Nombre del estudiante: Wilmer Daniel Cáceres
# Grupo: 213022A_2204
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 1: Evaluación del nivel de compromiso de sesiones
# Código fuente: autoría propia

# -----------------------------------------------------------

# Constantes del problema
DURACION_ALTA = 180
CLICKS_ALTOS = 8
DURACION_BAJA = 60
CLICKS_BAJOS = 3

# Matriz:
# [ID del Cliente, Duración de la sesión, Número de clics]
sesiones = [
    [101, 240, 12],
    [102, 45, 2],
    [103, 150, 6],
    [104, 200, 5],
    [105, 90, 10]
]


def clasificar_compromiso(duracion, clics):
    """Calcula el nivel de compromiso de una sesión."""

    if duracion > DURACION_ALTA and clics > CLICKS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICKS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


def leer_entero(mensaje, minimo=0):
    """Solicita un número entero válido al usuario."""

    numero_valido = False

    while not numero_valido:
        texto = input(mensaje)

        try:
            numero = int(texto)

            if numero >= minimo:
                numero_valido = True
            else:
                print(f"Error: el valor debe ser mayor o igual a {minimo}.")

        except ValueError:
            print("Error: debe ingresar un número entero.")

    return numero


def mostrar_informe(matriz):
    """Muestra el ID del cliente y su nivel de compromiso."""

    print("\n========== INFORME DE COMPROMISO ==========")
    print(f"{'ID Cliente':<15}{'Clasificación'}")
    print("-" * 40)

    for fila_sesion in matriz:
        id_cliente = fila_sesion[0]
        duracion = fila_sesion[1]
        clics = fila_sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<15}{clasificacion}")

    print("-" * 40)


def actualizar_sesion(matriz):
    """Permite actualizar la duración y los clics de una sesión."""

    print("\nClientes registrados:")

    for posicion in range(len(matriz)):
        print(f"{posicion + 1}. Cliente ID: {matriz[posicion][0]}")

    numero_sesion = 0

    while numero_sesion < 1 or numero_sesion > len(matriz):
        numero_sesion = leer_entero(
            f"Seleccione la sesión (1-{len(matriz)}): ", 1
        )

        if numero_sesion > len(matriz):
            print("Error: número de sesión no válido.")
            numero_sesion = 0

    fila_sesion = matriz[numero_sesion - 1]

    fila_sesion[1] = leer_entero(
        "Ingrese la duración de la sesión en segundos: "
    )

    fila_sesion[2] = leer_entero(
        "Ingrese el número de clics realizados: "
    )

    print("Sesión actualizada correctamente.")


def menu_principal():
    """Muestra el menú hasta que el usuario decida salir."""

    opcion_menu = ""

    while opcion_menu != "3":

        print("\n===== SISTEMA DE COMPROMISO DE CLIENTES =====")
        print("1. Mostrar informe de compromiso")
        print("2. Actualizar datos de una sesión")
        print("3. Salir")

        opcion_menu = input("Seleccione una opción: ").strip()

        if opcion_menu == "1":
            mostrar_informe(sesiones)

        elif opcion_menu == "2":
            actualizar_sesion(sesiones)

        elif opcion_menu == "3":
            print("¡Gracias por utilizar el sistema!")

        else:
            print("Opción no válida. Ingrese 1, 2 o 3.")


# Ejecución principal del programa
if __name__ == "__main__":
    menu_principal()
