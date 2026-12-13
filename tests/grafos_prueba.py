"""Grafos de prueba con numero cromatico conocido."""

CASOS_PRUEBA = [
    (
        "Grafo vacio",
        {},
        0
    ),
    (
        "Vertice aislado",
        {0: []},
        1
    ),
    (
        "Grafo sin aristas",
        {v: [] for v in range(5)},
        1
    ),
    (
        "Camino P5",
        {
            0: [1],
            1: [0, 2],
            2: [1, 3],
            3: [2, 4],
            4: [3]
        },
        2
    ),
    (
        "Estrella K1,4",
        {
            0: [1, 2, 3, 4],
            1: [0],
            2: [0],
            3: [0],
            4: [0]
        },
        2
    ),
    (
        "Triangulo K3",
        {
            0: [1, 2],
            1: [0, 2],
            2: [0, 1]
        },
        3
    ),
    (
        "Ciclo par C4",
        {
            0: [1, 3],
            1: [0, 2],
            2: [1, 3],
            3: [0, 2]
        },
        2
    ),
    (
        "Ciclo impar C5",
        {
            0: [1, 4],
            1: [0, 2],
            2: [1, 3],
            3: [2, 4],
            4: [0, 3]
        },
        3
    ),
    (
        "Grafo completo K4",
        {
            v: [u for u in range(4) if u != v]
            for v in range(4)
        },
        4
    ),
    (
        "Grafo corona",
        {
            0: [3, 5],
            1: [2, 4],
            2: [1, 5],
            3: [0, 4],
            4: [1, 3],
            5: [0, 2]
        },
        2
    )
]

GRAFO_CORONA = CASOS_PRUEBA[-1][1]
