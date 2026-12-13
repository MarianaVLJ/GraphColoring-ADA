# Welsh-Powell

## Descripcion

Welsh-Powell es un algoritmo voraz que ordena los vertices
por grado descendente y asigna a cada vertice el primer
color disponible que no utilicen sus vecinos coloreados.

Garantiza un coloreo valido, pero no necesariamente optimo.

## Pseudocodigo

WelshPowell(G):
    Ordenar vertices por grado descendente
    Crear diccionario de coloreo vacio

    Para cada vertice v:
        Obtener los colores prohibidos de sus vecinos
        color = 0

        Mientras color este prohibido:
            color = color + 1

        Asignar color al vertice v

    Contar los colores diferentes utilizados
    Retornar numero_colores y coloreo

## Complejidad temporal

Sea n el numero de vertices y m el numero de aristas.

| Operacion | Complejidad |
|---|---|
| Calcular grados | O(n) |
| Ordenar vertices | O(n log n) |
| Recorrer vertices y vecinos | O(n + m) |
| Buscar colores disponibles | O(n + m) |
| Contar colores utilizados | O(n) |

Considerando operaciones de diccionarios y conjuntos
de costo promedio constante:

T(n,m) = O(n log n + m)

Como un grafo simple tiene como maximo n(n-1)/2 aristas,
la complejidad temporal en el peor caso respecto a n es:

T(n) = O(n^2)

## Complejidad espacial

- Lista de vertices ordenados: O(n).
- Diccionario de coloreo: O(n).
- Conjunto temporal de colores prohibidos: O(n).

Espacio auxiliar: O(n).

Incluyendo el almacenamiento del grafo: O(n + m).

## Ventajas

- Implementacion sencilla.
- Complejidad polinomica.
- Produce coloreos validos.
- No necesita retroceso.
- Adecuado para grafos grandes.

## Limitaciones

- No garantiza una solucion optima.
- Depende del orden de los vertices.
- El criterio de desempate puede afectar el resultado.

## Criterio de desempate

En caso de igualdad de grados, se procesa primero
el vertice con menor identificador.

## Resultados de pruebas individuales

| Grafo | Optimo | Welsh-Powell | Valido |
|---|---|---|---|
| Vacio | 0 | 0 | Si |
| Sin aristas | 1 | 1 | Si |
| Triangulo K3 | 3 | 3 | Si |
| Ciclo C4 | 2 | 2 | Si |
| Completo K4 | 4 | 4 | Si |
| Grafo corona | 2 | 3 | Si |

Las seis pruebas fueron superadas.

## Ejecucion de pruebas

python demo_welsh_powell.py
