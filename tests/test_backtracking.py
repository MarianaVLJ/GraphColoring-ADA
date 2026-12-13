"""Tests del backtracking exacto; grafos locales para no depender de otros módulos.
TODO: reemplazar _es_valido por grafo.validar_coloreo cuando esté implementado."""

import random
import unittest
from itertools import product

from algoritmos.backtracking import (
    TiempoAgotado,
    backtracking,
    backtracking_detallado,
    clique_voraz,
    ordenar_por_grado,
)


# ---------- utilidades ----------

def _es_valido(grafo, coloreo):
    """Todos los vértices tienen color y ninguna arista une dos del mismo color."""
    if set(coloreo) != set(grafo):
        return False
    return all(coloreo[u] != coloreo[v] for u in grafo for v in grafo[u])


def _desde_aristas(n, aristas):
    grafo = {v: [] for v in range(n)}
    for u, v in aristas:
        grafo[u].append(v)
        grafo[v].append(u)
    return grafo


def camino(n):
    return _desde_aristas(n, [(i, i + 1) for i in range(n - 1)])


def ciclo(n):
    return _desde_aristas(n, [(i, (i + 1) % n) for i in range(n)])


def completo(n):
    return _desde_aristas(n, [(i, j) for i in range(n) for j in range(i + 1, n)])


def bipartito_completo(a, b):
    return _desde_aristas(a + b, [(i, a + j) for i in range(a) for j in range(b)])


def corona(k):
    """u_i = 2i, v_j = 2j+1, arista u_i—v_j si i != j. χ = 2."""
    return _desde_aristas(
        2 * k, [(2 * i, 2 * j + 1) for i in range(k) for j in range(k) if i != j]
    )


def petersen():
    externo = [(i, (i + 1) % 5) for i in range(5)]
    radios = [(i, i + 5) for i in range(5)]
    interno = [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    return _desde_aristas(10, externo + radios + interno)


def aleatorio(n, p, semilla):
    """Generador local G(n, p) solo para tests (no reemplaza a generador.py)."""
    rng = random.Random(semilla)
    return _desde_aristas(
        n, [(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < p]
    )


def chi_fuerza_bruta(grafo):
    """χ probando TODAS las asignaciones; solo viable para grafos muy pequeños."""
    vertices = list(grafo)
    if not vertices:
        return 0
    for k in range(1, len(vertices) + 1):
        for colores in product(range(k), repeat=len(vertices)):
            if _es_valido(grafo, dict(zip(vertices, colores))):
                return k


# ---------- tests ----------

class TestCasosConocidos(unittest.TestCase):

    def comprobar(self, grafo, chi_esperado):
        numero, coloreo = backtracking(grafo)
        self.assertEqual(numero, chi_esperado)
        self.assertTrue(_es_valido(grafo, coloreo))
        self.assertEqual(len(set(coloreo.values())), numero)

    def test_grafo_vacio(self):
        self.assertEqual(backtracking({}), (0, {}))

    def test_un_vertice(self):
        self.comprobar({0: []}, 1)

    def test_sin_aristas(self):
        self.comprobar({0: [], 1: [], 2: []}, 1)

    def test_camino(self):
        self.comprobar(camino(6), 2)

    def test_ciclo_par(self):
        self.comprobar(ciclo(8), 2)

    def test_ciclo_impar(self):
        self.comprobar(ciclo(7), 3)

    def test_completo(self):
        for n in range(1, 8):
            with self.subTest(n=n):
                self.comprobar(completo(n), n)

    def test_bipartito_completo(self):
        self.comprobar(bipartito_completo(3, 4), 2)

    def test_corona(self):
        for k in range(3, 7):
            with self.subTest(k=k):
                self.comprobar(corona(k), 2)

    def test_petersen(self):
        self.comprobar(petersen(), 3)


class TestContraFuerzaBruta(unittest.TestCase):

    def test_grafos_aleatorios_pequenos(self):
        for semilla in range(50):
            for p in (0.2, 0.5, 0.8):
                grafo = aleatorio(6, p, semilla)
                with self.subTest(semilla=semilla, p=p):
                    numero, coloreo = backtracking(grafo)
                    self.assertEqual(numero, chi_fuerza_bruta(grafo))
                    self.assertTrue(_es_valido(grafo, coloreo))


class TestPropiedades(unittest.TestCase):

    def test_no_modifica_el_grafo(self):
        grafo = petersen()
        copia = {v: list(vecinos) for v, vecinos in grafo.items()}
        backtracking(grafo)
        self.assertEqual(grafo, copia)

    def test_cota_superior_delta_mas_uno(self):
        for semilla in range(20):
            grafo = aleatorio(12, 0.5, semilla)
            delta = max(len(vecinos) for vecinos in grafo.values())
            self.assertLessEqual(backtracking(grafo)[0], delta + 1)

    def test_clique_es_cota_inferior(self):
        for semilla in range(20):
            grafo = aleatorio(10, 0.5, semilla)
            lb = clique_voraz(grafo, ordenar_por_grado(grafo))
            self.assertLessEqual(lb, backtracking(grafo)[0])

    def test_orden_por_grado_con_desempate(self):
        grafo = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2]}
        self.assertEqual(ordenar_por_grado(grafo), [1, 2, 0, 3])

    def test_detallado_cuenta_nodos(self):
        resultado = backtracking_detallado(ciclo(5))
        self.assertEqual(resultado["numero_colores"], 3)
        self.assertFalse(resultado["timeout"])
        self.assertGreater(resultado["nodos"], 0)

    def test_timeout(self):
        grafo = aleatorio(30, 0.5, 0)
        resultado = backtracking_detallado(grafo, limite_segundos=0)
        self.assertTrue(resultado["timeout"])
        self.assertIsNone(resultado["numero_colores"])
        with self.assertRaises(TiempoAgotado):
            backtracking(grafo, limite_segundos=0)


if __name__ == "__main__":
    unittest.main()
