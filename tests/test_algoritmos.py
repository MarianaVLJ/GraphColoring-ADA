"""Pruebas unitarias de los algoritmos de coloreo."""

import pytest
from copy import deepcopy

from algoritmos.backtracking import backtracking
from algoritmos.welsh_powell import welsh_powell
from tests.grafos_prueba import CASOS_PRUEBA, GRAFO_CORONA


def es_coloreo_valido(grafo, coloreo):
    """Comprueba cobertura y ausencia de conflictos."""

    if set(grafo) != set(coloreo):
        return False

    if any(
        not isinstance(c, int) or c < 0
        for c in coloreo.values()
    ):
        return False

    return all(
        coloreo[v] != coloreo[u]
        for v in grafo
        for u in grafo[v]
    )


@pytest.mark.parametrize("nombre,grafo,optimo", CASOS_PRUEBA)
def test_validez_backtracking(nombre, grafo, optimo):

    cantidad, coloreo = backtracking(grafo)

    assert es_coloreo_valido(grafo, coloreo)
    assert cantidad == len(set(coloreo.values()))


@pytest.mark.parametrize("nombre,grafo,optimo", CASOS_PRUEBA)
def test_validez_welsh_powell(nombre, grafo, optimo):

    cantidad, coloreo = welsh_powell(grafo)

    assert es_coloreo_valido(grafo, coloreo)
    assert cantidad == len(set(coloreo.values()))


@pytest.mark.parametrize("nombre,grafo,optimo", CASOS_PRUEBA)
def test_optimalidad_backtracking(nombre, grafo, optimo):

    cantidad, _ = backtracking(grafo)

    assert cantidad == optimo


@pytest.mark.parametrize("nombre,grafo,optimo", CASOS_PRUEBA)
def test_cota_welsh_powell(nombre, grafo, optimo):

    cantidad, _ = welsh_powell(grafo)

    delta = max(
        (len(vecinos) for vecinos in grafo.values()),
        default=0
    )

    assert cantidad <= delta + 1
    assert cantidad >= optimo


@pytest.mark.parametrize("nombre,grafo,optimo", CASOS_PRUEBA)
def test_comparacion_algoritmos(nombre, grafo, optimo):

    colores_bt, _ = backtracking(grafo)
    colores_wp, _ = welsh_powell(grafo)

    assert colores_bt == optimo
    assert colores_bt <= colores_wp


@pytest.mark.parametrize("nombre,grafo,optimo", CASOS_PRUEBA)
def test_grafo_no_modificado(nombre, grafo, optimo):

    original = deepcopy(grafo)

    backtracking(grafo)
    assert grafo == original

    welsh_powell(grafo)
    assert grafo == original


def test_contraejemplo_welsh_powell():

    colores_bt, coloreo_bt = backtracking(GRAFO_CORONA)
    colores_wp, coloreo_wp = welsh_powell(GRAFO_CORONA)

    assert es_coloreo_valido(GRAFO_CORONA, coloreo_bt)
    assert es_coloreo_valido(GRAFO_CORONA, coloreo_wp)

    assert colores_bt == 2
    assert colores_wp == 3


def test_determinismo_welsh_powell():

    resultado1 = welsh_powell(GRAFO_CORONA)
    resultado2 = welsh_powell(GRAFO_CORONA)

    assert resultado1 == resultado2
