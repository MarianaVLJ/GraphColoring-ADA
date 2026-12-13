def welsh_powell(grafo):
    """
    Colorea un grafo mediante la heuristica de Welsh-Powell.
    Retorna el numero de colores y el diccionario de coloreo.
    """

    # 1. Ordenar vertices por grado descendente.
    # En caso de empate, por identificador ascendente.
    vertices_ordenados = sorted(
        grafo,
        key=lambda v: (-len(grafo[v]), v)
    )

    # 2. Almacenar los colores asignados.
    coloreo = {}

    # 3. Recorrer los vertices ordenados.
    for vertice in vertices_ordenados:

        # Obtener los colores de los vecinos ya coloreados.
        colores_prohibidos = {
            coloreo[vecino]
            for vecino in grafo[vertice]
            if vecino in coloreo
        }

        # 4. Buscar el primer color disponible.
        color = 0

        while color in colores_prohibidos:
            color += 1

        # 5. Asignar el color al vertice.
        coloreo[vertice] = color

    # 6. Contar los colores utilizados.
    numero_colores = len(set(coloreo.values()))

    # 7. Retornar los resultados.
    return numero_colores, coloreo
