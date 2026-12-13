# Demostración matemática y contraejemplo

## 1. Definiciones

- G = (V, E): grafo simple no dirigido.
- Delta: grado máximo del grafo.
- chi(G): número cromático exacto.
- C_WP(G): número de colores utilizados por Welsh-Powell.

## 2. Validez del coloreo

Welsh-Powell asigna a cada vértice un color que no ha
sido utilizado por sus vecinos previamente coloreados.

Cuando se colorea el segundo extremo de una arista,
se evita el color asignado al primer extremo.

Por lo tanto, al finalizar, ninguna arista conecta
dos vértices del mismo color.

## 3. Demostración de la cota Delta + 1

Sea v un vértice cualquiera del grafo.

Por definición:

    grado(v) <= Delta

Los vecinos previamente coloreados pueden prohibir
como máximo grado(v) colores diferentes.

Por tanto, entre Delta + 1 colores disponibles,
siempre existe al menos uno que no está prohibido.

Como Welsh-Powell selecciona el primer color disponible,
nunca necesita utilizar más de Delta + 1 colores.

En consecuencia:

    chi(G) <= C_WP(G) <= Delta + 1

Esta propiedad es válida independientemente del orden
de procesamiento de los vértices.

## 4. Contraejemplo de optimalidad

Consideramos un grafo corona de seis vértices:

    0: [3, 5]
    1: [2, 4]
    2: [1, 5]
    3: [0, 4]
    4: [1, 3]
    5: [0, 2]

Características:

- Número de vértices: 6.
- Número de aristas: 6.
- Grado máximo: 2.
- Número cromático exacto: 2.

Todos los vértices tienen grado 2, por lo que nuestra
implementación desempata por identificador ascendente.

Orden: 0, 1, 2, 3, 4, 5.

## 5. Ejecución de Welsh-Powell

| Vértice | Colores prohibidos | Color asignado |
|---|---|---|
| 0 | Ninguno | 0 |
| 1 | Ninguno | 0 |
| 2 | 0 | 1 |
| 3 | 0 | 1 |
| 4 | 0, 1 | 2 |
| 5 | 0, 1 | 2 |

Resultado: 3 colores.

## 6. Solución óptima

El grafo es bipartito y admite las particiones:

    A = {0, 2, 4}
    B = {1, 3, 5}

No existen aristas entre vértices de una misma
partición. Por tanto, es posible colorear cada
partición con un color diferente.

Como el grafo contiene aristas, un solo color
no es suficiente.

Por consiguiente, chi(G) = 2.

## 7. Comparación

| Propiedad | Resultado |
|---|---|
| Grado máximo | 2 |
| Número cromático exacto | 2 |
| Colores de Welsh-Powell | 3 |
| Cota Delta + 1 | 3 |

Se cumple:

    2 <= 3 <= 3

Welsh-Powell obtiene un coloreo válido y respeta
la cota superior, pero no alcanza el óptimo.

## 8. Validación automatizada

Se implementaron 62 pruebas conjuntas para verificar:

- Validez de los coloreos.
- Optimalidad de Backtracking en grafos conocidos.
- Cumplimiento de la cota Delta + 1.
- Conservación del grafo original.
- Contraejemplo de Welsh-Powell.
- Determinismo del algoritmo.

La ejecución conjunta de las pruebas del repositorio
obtuvo 79 pruebas y 161 subpruebas superadas, sin fallos.

Comando de ejecución:

    python -m pytest tests/ -p no:sugar -q

## 9. Conclusión

Welsh-Powell garantiza un coloreo válido con un máximo
de Delta + 1 colores, pero su estrategia voraz no
garantiza encontrar el número cromático exacto.
