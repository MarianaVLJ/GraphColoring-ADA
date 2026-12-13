"""Coloreo exacto por backtracking: prueba k = LB, LB+1, ... hasta hallar χ(G).
Peor caso O(k^n · Δ) por cada k; k-coloreabilidad es NP-completo para k >= 3."""

import time


class TiempoAgotado(Exception):
    """Búsqueda interrumpida por superar el límite de tiempo."""


def backtracking(grafo, limite_segundos=None):
    """Devuelve (numero_colores, coloreo). Lanza TiempoAgotado si excede el límite."""
    resultado = backtracking_detallado(grafo, limite_segundos)
    if resultado["timeout"]:
        raise TiempoAgotado(
            f"Se superó el límite de {limite_segundos} s "
            f"tras explorar {resultado['nodos']} nodos"
        )
    return resultado["numero_colores"], resultado["coloreo"]


def backtracking_detallado(grafo, limite_segundos=60.0):
    """Como backtracking(), pero devuelve dict con nodos explorados y timeout.
    Claves: numero_colores, coloreo, nodos, timeout, cota_inferior."""
    if not grafo:
        return _resultado(0, {}, 0, False, 0)

    orden = ordenar_por_grado(grafo)
    cota_inferior = clique_voraz(grafo, orden)
    estado = {
        "nodos": 0,
        "limite": None if limite_segundos is None
        else time.perf_counter() + limite_segundos,
    }

    # Termina a lo más en k = Δ + 1, que siempre es suficiente.
    k = cota_inferior
    while True:
        try:
            coloreo = es_k_coloreable(grafo, orden, k, estado)
        except TiempoAgotado:
            return _resultado(None, None, estado["nodos"], True, cota_inferior)
        if coloreo is not None:
            return _resultado(k, coloreo, estado["nodos"], False, cota_inferior)
        k += 1


def ordenar_por_grado(grafo):
    """Grado descendente, empate por id ascendente (mismo orden que Welsh-Powell)."""
    return sorted(grafo, key=lambda v: (-len(grafo[v]), v))


def clique_voraz(grafo, orden):
    """Tamaño de una clique voraz: cota inferior de χ. O(n^3), no garantiza la máxima."""
    vecinos = {v: set(grafo[v]) for v in grafo}
    mejor = 1
    for inicio in orden:
        clique = [inicio]
        for v in orden:
            if v != inicio and all(v in vecinos[u] for u in clique):
                clique.append(v)
        mejor = max(mejor, len(clique))
    return mejor


def es_k_coloreable(grafo, orden, k, estado):
    """Devuelve un coloreo con a lo más k colores, o None si no existe."""
    coloreo = {}
    if _colorear_desde(0, grafo, orden, k, coloreo, -1, estado):
        return dict(coloreo)
    return None


def _colorear_desde(i, grafo, orden, k, coloreo, max_usado, estado):
    """Colorea orden[i:] con orden[:i] ya coloreado; max_usado = mayor color asignado."""
    estado["nodos"] += 1
    if estado["limite"] is not None and time.perf_counter() > estado["limite"]:
        raise TiempoAgotado

    if i == len(orden):
        return True

    v = orden[i]
    colores_vecinos = {coloreo[u] for u in grafo[v] if u in coloreo}
    # Ruptura de simetría: solo colores ya usados o uno nuevo.
    tope = min(max_usado + 1, k - 1)

    for color in range(tope + 1):
        if color in colores_vecinos:
            continue  # poda: color ocupado por un vecino
        coloreo[v] = color
        if _colorear_desde(i + 1, grafo, orden, k, coloreo,
                           max(max_usado, color), estado):
            return True
        del coloreo[v]  # backtrack

    return False


def _resultado(numero_colores, coloreo, nodos, timeout, cota_inferior):
    return {
        "numero_colores": numero_colores,
        "coloreo": coloreo,
        "nodos": nodos,
        "timeout": timeout,
        "cota_inferior": cota_inferior,
    }
