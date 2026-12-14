import random
from grafo import crear_grafo, agregar_arista


def generar_grafo(n, densidad, semilla=None):
    if n < 0:
        raise ValueError("El número de vértices no puede ser negativo.")
    if not (0.0 <= densidad <= 1.0):
        raise ValueError("La densidad debe estar entre 0.0 y 1.0.")

    rng = random.Random(semilla)
    grafo = crear_grafo(n)

    # Recorrer cada par único (i, j) con i < j para grafo simple no dirigido
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < densidad:
                agregar_arista(grafo, i, j)

    return grafo


def calcular_densidad_real(grafo):
    """Calcula la densidad real de un grafo no dirigido simple: 2|E| / (n(n - 1))"""
    n = len(grafo)
    if n < 2:
        return 0.0

    # Cada arista aparece dos veces en la lista de adyacencia no dirigida
    num_aristas = sum(len(vecinos) for vecinos in grafo.values()) // 2
    aristas_maximas = n * (n - 1) / 2
    return num_aristas / aristas_maximas