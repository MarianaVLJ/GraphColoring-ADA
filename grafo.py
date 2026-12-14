
def crear_grafo(num_vertices):
    """grafo no dirigido vacío con vértices etiquetados de 0 a num_vertices - 1"""
    if num_vertices < 0:
        raise ValueError("El número de vértices no puede ser negativo.")
    return {i: [] for i in range(num_vertices)}


def agregar_arista(grafo, u, v):
    """Agrega una arista no dirigida entre u y v, evitando bucles y duplicados."""
    if u not in grafo or v not in grafo:
        raise ValueError(f"Los vértices ({u}, {v}) deben existir en el grafo.")
    if u == v:
        return  

    if v not in grafo[u]:
        grafo[u].append(v)
    if u not in grafo[v]:
        grafo[v].append(u)


def obtener_grados(grafo):
    """Devuelve un diccionario {vertice: grado} con el grado de cada vértice."""
    return {v: len(vecinos) for v, vecinos in grafo.items()}


def validar_coloreo(grafo, coloreo):
    """Verifica que todos los vértices tengan un color válido y que ningún par de
    vértices adyacentes comparta el mismo color."""
    if not isinstance(coloreo, dict):
        return False

    # 1 todos los vértices del grafo deben estar coloreados
    if set(coloreo.keys()) != set(grafo.keys()):
        return False

    # 2 los colores deben ser enteros no negativos y ningún vecino debe repetir color
    for u, vecinos in grafo.items():
        color_u = coloreo[u]
        if not isinstance(color_u, int) or color_u < 0:
            return False
        for v in vecinos:
            if v not in coloreo or coloreo[v] == color_u:
                return False

    return True