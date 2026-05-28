import random  # Librería estándar de Python para generar números aleatorios

# -------------------------------------------------------
# DATOS DE LA RULETA EUROPEA
# En la ruleta europea los números rojos y negros NO siguen
# un patrón matemático simple, están fijos por diseño del tablero.
# Por eso los guardamos en listas estáticas.
# -------------------------------------------------------

NUMEROS_ROJOS = [1, 3, 5, 7, 9, 12, 14, 16, 18,
                 19, 21, 23, 25, 27, 30, 32, 34, 36]

NUMEROS_NEGROS = [2, 4, 6, 8, 10, 11, 13, 15, 17,
                  20, 22, 24, 26, 28, 29, 31, 33, 35]

# El 0 es el único número VERDE


def girar_ruleta():
    """
    Genera un número aleatorio entre 0 y 36 (inclusive).
    Simula el giro de la ruleta.
    """
    return random.randint(0, 36)  # randint incluye ambos extremos


def obtener_color(numero):
    """
    Determina el color del número.
    Retorna: 'Verde', 'Rojo' o 'Negro'
    """
    if numero == 0:
        return "Verde 🟢"
    elif numero in NUMEROS_ROJOS:
        return "Rojo 🔴"
    else:
        return "Negro ⚫"


def obtener_paridad(numero):
    """
    Determina si el número es par o impar.
    El 0 no cuenta como par ni impar en la ruleta.
    """
    if numero == 0:
        return "N/A (el 0 no tiene paridad)"
    elif numero % 2 == 0:  # El operador % da el residuo de la división
        return "Par"
    else:
        return "Impar"


def obtener_docena(numero):
    """
    Determina a qué docena pertenece el número.
    1ra docena: 1-12  |  2da docena: 13-24  |  3ra docena: 25-36
    El 0 no pertenece a ninguna docena.
    """
    if numero == 0:
        return "N/A (el 0 no pertenece a ninguna docena)"
    elif 1 <= numero <= 12:
        return "1ra docena (1-12)"
    elif 13 <= numero <= 24:
        return "2da docena (13-24)"
    else:
        return "3ra docena (25-36)"


def mostrar_resultado(numero):
    """
    Imprime en consola el reporte completo del giro.
    """
    print("\n" + "="*40)
    print("       🎰 RESULTADO DEL GIRO 🎰")
    print("="*40)
    print(f"  Número:   {numero}")
    print(f"  Color:    {obtener_color(numero)}")
    print(f"  Paridad:  {obtener_paridad(numero)}")
    print(f"  Docena:   {obtener_docena(numero)}")
    print("="*40 + "\n")


def simulador():
    """
    Función principal que controla el flujo del programa.
    Permite al usuario girar la ruleta las veces que quiera.
    """
    print("\n¡Bienvenido al Simulador de Ruleta Europea!")
    print("--------------------------------------------")

    while True:  # Bucle que se repite hasta que el usuario quiera salir
        entrada = input("Presiona ENTER para girar la ruleta (o escribe 'salir'): ")

        if entrada.lower() == "salir":
            print("\nGracias por jugar. ¡Hasta pronto!")
            break  # Sale del bucle while

        numero_ganador = girar_ruleta()
        mostrar_resultado(numero_ganador)


# Punto de entrada del programa
# Esto asegura que simulador() solo se ejecute si corres este archivo directamente
if __name__ == "__main__":
    simulador()