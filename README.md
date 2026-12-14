# GraphColoring-ADA

## Trabajo final de Análisis y Diseño de Algoritmos

**Grupo 6**

**Tema:** Coloreo de grafos: Backtracking vs. heurística de Welsh-Powell.

## Objetivo

Implementar y comparar dos algoritmos de coloreo de grafos, evaluando su tiempo de ejecución y la cantidad de colores utilizados en grafos de diferentes tamaños y densidades.

## Distribución de responsabilidades

| Integrante | Responsabilidad | Archivos |
|---|---|---|
| 1 | Generación, validación y visualización de grafos | grafo.py, generador.py, visualizacion.py |
| 2 | Backtracking y análisis de complejidad | algoritmos/backtracking.py |
| 3 | Welsh-Powell y análisis de complejidad | algoritmos/welsh_powell.py |
| 4 | Demostraciones matemáticas y pruebas | tests/ |
| 5 | Experimentación, gráficas e integración | experimentos.py, graficas.py, main.py |

## Acuerdos técnicos

- Lenguaje de programación: Python.
- Los grafos serán simples, no dirigidos y sin bucles.
- Se utilizarán diccionarios de listas de adyacencia.
- Los vértices se identificarán mediante números enteros desde 0.
- Los colores se identificarán mediante números enteros desde 0.
- Ambos algoritmos deben devolver una tupla con el número de colores y el diccionario de coloreo.
- Los algoritmos no deben modificar el grafo original.
- Welsh-Powell ordenará los vértices por grado descendente y, en caso de empate, por identificador ascendente.
- No se utilizarán algoritmos de coloreo implementados en librerías externas.

## Ejemplo de grafo

    grafo = {
        0: [1, 2],
        1: [0, 2],
        2: [0, 1, 3],
        3: [2]
    }

## Formato de retorno de los algoritmos

    numero_colores = 3

    coloreo = {
        0: 0,
        1: 1,
        2: 2,
        3: 0
    }

    return numero_colores, coloreo

## Funciones acordadas

    generar_grafo(n, densidad, semilla=None)
    validar_coloreo(grafo, coloreo)
    visualizar_grafo(grafo, coloreo)
    backtracking(grafo)
    welsh_powell(grafo)
    ejecutar_experimentos()
    generar_graficas()

La densidad será un valor entre 0 y 1. El parámetro semilla permitirá reproducir los grafos aleatorios.

## Experimentación

Se compararán ambos algoritmos utilizando:

- Vértices: 5, 10, 15, 20, 25 y 30.
- Densidades: 0.2, 0.5 y 0.8.
- 10 grafos por configuración, sujeto al tiempo disponible.
- Tiempo de ejecución en milisegundos.
- Número de colores utilizados.
- Diferencia respecto al óptimo.
- Porcentaje de soluciones óptimas.

Ambos algoritmos deberán ejecutarse sobre los mismos grafos. Las instancias que excedan el límite de tiempo deberán registrarse como timeout.

## Instalación

    python -m venv .venv
    python -m pip install -r requirements.txt

Se recomienda activar el entorno virtual antes de instalar las dependencias. En Windows PowerShell:

    .\.venv\Scripts\Activate.ps1

## Ramas de trabajo

- feature/grafos
- feature/backtracking
- feature/welsh-powell
- feature/tests
- feature/experimentos

Cada integrante deberá trabajar en su rama correspondiente y realizar un Pull Request para integrar sus cambios a main.

## Entregables

- Código fuente.
- Resultados experimentales en CSV.
- Gráficas experimentales.
- Diapositivas en PDF.
- Demostración matemática de la cota Δ + 1.
- Contraejemplo de Welsh-Powell.

## Estado del proyecto

En desarrollo.

## Interfaz grafica

Para ejecutar la demostracion interactiva:

    python interfaz.py

La interfaz permite:
- Seleccionar el grafo corona como contraejemplo.
- Generar grafos aleatorios configurando vertices, densidad y semilla.
- Comparar Backtracking y Welsh-Powell sobre el mismo grafo.
- Visualizar los coloreos obtenidos.
- Comparar tiempos, cantidad de colores y optimalidad.
- Guardar las visualizaciones.

## Ejecucion de experimentos

    python main.py

Se utilizan 180 grafos distribuidos en 18 configuraciones.
Ambos algoritmos trabajan sobre los mismos grafos y sus
coloreos son validados fuera de la medicion de tiempos.

## Validacion automatizada

    python -m pytest tests/ -p no:sugar -q

Resultado de la revision final:
- 79 pruebas aprobadas.
- 161 subpruebas aprobadas.
- 180 casos experimentales completados sin timeout.

