from algoritmos.backtracking import backtracking
from algoritmos.welsh_powell import welsh_powell

from grafo import crear_grafo, agregar_arista, validar_coloreo
from generador import generar_grafo, calcular_densidad_real
from visualizacion import comparar_coloreos


def mostrar_comparacion(grafo, nombre):

    cantidad_bt, coloreo_bt = backtracking(grafo)
    cantidad_wp, coloreo_wp = welsh_powell(grafo)

    print("\n========================================")
    print(nombre)
    print("========================================")

    print("Vertices:", len(grafo))
    print("Aristas:", sum(map(len, grafo.values())) // 2)
    print("Densidad real:", calcular_densidad_real(grafo))

    print("\nBACKTRACKING")
    print("Colores:", cantidad_bt)
    print("Valido:", validar_coloreo(grafo, coloreo_bt))

    print("\nWELSH-POWELL")
    print("Colores:", cantidad_wp)
    print("Valido:", validar_coloreo(grafo, coloreo_wp))

    print("\nDiferencia:", cantidad_wp - cantidad_bt)

    comparar_coloreos(
        grafo,
        coloreo_bt,
        coloreo_wp,
        ruta_guardado=f"resultados/demo_{nombre}.png"
    )


def main():

    print("COMPARACION DE ALGORITMOS")
    print("1. Grafo corona (contraejemplo)")
    print("2. Grafo aleatorio")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":

        grafo = crear_grafo(6)

        aristas = [
            (0, 3),
            (0, 5),
            (1, 2),
            (1, 4),
            (2, 5),
            (3, 4)
        ]

        for u, v in aristas:
            agregar_arista(grafo, u, v)

        mostrar_comparacion(grafo, "corona")

    elif opcion == "2":

        n = int(input("Numero de vertices: "))
        d = float(input("Densidad entre 0 y 1: "))

        grafo = generar_grafo(n, d, semilla=42)

        mostrar_comparacion(grafo, "aleatorio")

    else:
        print("Opcion no valida")


if __name__ == "__main__":
    main()
