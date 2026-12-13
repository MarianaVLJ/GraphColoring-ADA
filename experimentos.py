import csv
import os
import random
import time
from algoritmos.welsh_powell import welsh_powell
from algoritmos.backtracking import backtracking_detallado

def generar_grafo(n, densidad, semilla=None):
    rng = random.Random(semilla)
    grafo = {i: [] for i in range(n)}
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < densidad:
                grafo[i].append(j)
                grafo[j].append(i)
    return grafo

def ejecutar_experimentos(ruta_csv="resultados/resultados_experimentos.csv", limite_segundos=5.0):
    """Compara los algoritmos y registra sus resultados."""
    os.makedirs(os.path.dirname(ruta_csv), exist_ok=True)

    tamanos = [5, 10, 15, 20, 25, 30]
    densidades = [0.2, 0.5, 0.8]
    repeticiones = 10

    filas_detalle = []

    for n in tamanos:
        for d in densidades:
            for rep in range(repeticiones):
                semilla = n * 1000 + int(d * 100) + rep
                grafo = generar_grafo(n, d, semilla=semilla)

                # --- 1. Ejecutar Welsh-Powell ---
                inicio_wp = time.perf_counter()
                colores_wp, _ = welsh_powell(grafo)
                tiempo_wp_ms = (time.perf_counter() - inicio_wp) * 1000

                # --- 2. Ejecutar Backtracking sobre el MISMO grafo ---
                inicio_bt = time.perf_counter()
                res_bt = backtracking_detallado(grafo, limite_segundos=limite_segundos)
                tiempo_bt_ms = (time.perf_counter() - inicio_bt) * 1000

                timeout_bt = res_bt["timeout"]
                colores_bt = res_bt["numero_colores"]

                # --- 3. Calcular métricas respecto al óptimo ---
                if not timeout_bt and colores_bt is not None:
                    diferencia = colores_wp - colores_bt
                    es_optimo = 1 if colores_wp == colores_bt else 0
                else:
                    diferencia = "TIMEOUT"
                    es_optimo = "TIMEOUT"

                filas_detalle.append({
                    "vertices": n,
                    "densidad": d,
                    "repeticion": rep + 1,
                    "tiempo_bt_ms": round(tiempo_bt_ms, 4) if not timeout_bt else "TIMEOUT",
                    "colores_bt": colores_bt if not timeout_bt else "TIMEOUT",
                    "nodos_bt": res_bt["nodos"],
                    "cota_inferior_bt": res_bt["cota_inferior"],
                    "tiempo_wp_ms": round(tiempo_wp_ms, 4),
                    "colores_wp": colores_wp,
                    "diferencia_optimo": diferencia,
                    "es_optimo": es_optimo,
                    "timeout": timeout_bt,
                })

            print(f"Completado: N={n}, densidad={d}")

    with open(ruta_csv, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=filas_detalle[0].keys())
        writer.writeheader()
        writer.writerows(filas_detalle)

    print(f"\nCSV guardado en: {ruta_csv}")
    return ruta_csv
