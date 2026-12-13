from algoritmos.welsh_powell import welsh_powell


def probar(nombre, grafo, esperado):

    numero_colores, coloreo = welsh_powell(grafo)

    # Verificar que todos los vertices tengan un color.
    completo = set(coloreo) == set(grafo)

    # Verificar que no existan conflictos entre vecinos.
    valido = completo and all(
        coloreo[v] != coloreo[u]
        for v in grafo
        for u in grafo[v]
    )

    print("\n" + "=" * 45)
    print(nombre)
    print("=" * 45)
    print("Coloreo:", coloreo)
    print("Colores utilizados:", numero_colores)
    print("Colores esperados:", esperado)
    print("Coloreo valido:", valido)

    assert valido
    assert numero_colores == esperado
    assert numero_colores == len(set(coloreo.values()))

    grado_maximo = max(
        (len(vecinos) for vecinos in grafo.values()),
        default=0
    )

    assert numero_colores <= grado_maximo + 1


# PRUEBA 1: Grafo sin vertices
probar(
    "Grafo vacio",
    {},
    0
)


# PRUEBA 2: Grafo sin aristas
probar(
    "Grafo sin aristas",
    {
        0: [],
        1: [],
        2: []
    },
    1
)


# PRUEBA 3: Grafo triangular
probar(
    "Triangulo K3",
    {
        0: [1, 2],
        1: [0, 2],
        2: [0, 1]
    },
    3
)


# PRUEBA 4: Ciclo de cuatro vertices
probar(
    "Ciclo C4",
    {
        0: [1, 3],
        1: [0, 2],
        2: [1, 3],
        3: [0, 2]
    },
    2
)


# PRUEBA 5: Grafo completo de cuatro vertices
probar(
    "Grafo completo K4",
    {
        0: [1, 2, 3],
        1: [0, 2, 3],
        2: [0, 1, 3],
        3: [0, 1, 2]
    },
    4
)


# PRUEBA 6: Contraejemplo de Welsh-Powell
# El numero cromatico exacto es 2,
# pero Welsh-Powell utiliza 3 colores con este orden.
probar(
    "Grafo corona de seis vertices",
    {
        0: [3, 5],
        1: [2, 4],
        2: [1, 5],
        3: [0, 4],
        4: [1, 3],
        5: [0, 2]
    },
    3
)

print("\nTodas las pruebas fueron superadas.")