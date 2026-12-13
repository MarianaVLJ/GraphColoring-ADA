import csv
import os
from collections import defaultdict
import matplotlib.pyplot as plt


def generar_graficas(ruta_csv="resultados/resultados_experimentos.csv", carpeta_salida="resultados"):
    """Genera graficas de los resultados experimentales."""
    os.makedirs(carpeta_salida, exist_ok=True)

    grupos = defaultdict(list)
    with open(ruta_csv, mode="r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            key = (int(row["vertices"]), float(row["densidad"]))
            grupos[key].append(row)

    resumen = {}
    for (n, d), filas in grupos.items():
        bt_validos = [r for r in filas if r["timeout"] == "False"]
        t_wp = sum(float(r["tiempo_wp_ms"]) for r in filas) / len(filas)
        c_wp = sum(float(r["colores_wp"]) for r in filas) / len(filas)

        if bt_validos:
            t_bt = sum(float(r["tiempo_bt_ms"]) for r in bt_validos) / len(bt_validos)
            c_bt = sum(float(r["colores_bt"]) for r in bt_validos) / len(bt_validos)
            dif_opt = sum(float(r["diferencia_optimo"]) for r in bt_validos) / len(bt_validos)
            pct_opt = (sum(int(r["es_optimo"]) for r in bt_validos) / len(bt_validos)) * 100
        else:
            t_bt, c_bt, dif_opt, pct_opt = None, None, None, None

        resumen[(n, d)] = {
            "t_bt": t_bt,
            "c_bt": c_bt,
            "t_wp": t_wp,
            "c_wp": c_wp,
            "dif_opt": dif_opt,
            "pct_opt": pct_opt,
        }

    tamanos = sorted({k[0] for k in resumen})
    densidades = sorted({k[1] for k in resumen})

    # --- GRÁFICA 1: Tiempo de ejecución (ms) vs Vértices ---
    plt.figure(figsize=(9, 5))
    for d in densidades:
        xs_bt = [n for n in tamanos if resumen[(n, d)]["t_bt"] is not None]
        ys_bt = [resumen[(n, d)]["t_bt"] for n in xs_bt]
        plt.plot(xs_bt, ys_bt, marker="o", label=f"Backtracking (d={d})")

        ys_wp = [resumen[(n, d)]["t_wp"] for n in tamanos]
        plt.plot(tamanos, ys_wp, marker="s", linestyle="--", label=f"Welsh-Powell (d={d})")

    plt.title("Tiempo de Ejecución: Backtracking vs Welsh-Powell")
    plt.xlabel("Número de Vértices (N)")
    plt.ylabel("Tiempo promedio (ms) [Escala Log]")
    plt.yscale("log")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend(ncol=2, fontsize=8)
    plt.tight_layout()
    plt.savefig(f"{carpeta_salida}/1_tiempo_vs_vertices.png", dpi=300)
    plt.close()

    # --- GRÁFICA 2: Cantidad de colores utilizados vs Vértices (Densidad 0.5) ---
    d_ref = 0.5
    xs_bt = [n for n in tamanos if resumen[(n, d_ref)]["c_bt"] is not None]
    plt.figure(figsize=(8, 5))
    plt.plot(xs_bt, [resumen[(n, d_ref)]["c_bt"] for n in xs_bt], marker="o", color="#2ca02c", label="Backtracking (Óptimo)")
    plt.plot(tamanos, [resumen[(n, d_ref)]["c_wp"] for n in tamanos], marker="s", linestyle="--", color="#ff7f0e", label="Welsh-Powell")
    plt.title("Número de Colores Utilizados vs Vértices (Densidad = 0.5)")
    plt.xlabel("Número de Vértices (N)")
    plt.ylabel("Promedio de Colores")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{carpeta_salida}/2_colores_vs_vertices.png", dpi=300)
    plt.close()

    # --- GRÁFICA 3: Diferencia promedio respecto al óptimo ---
    plt.figure(figsize=(8, 5))
    for d in densidades:
        xs_dif = [n for n in tamanos if resumen[(n, d)]["dif_opt"] is not None]
        ys_dif = [resumen[(n, d)]["dif_opt"] for n in xs_dif]
        plt.plot(xs_dif, ys_dif, marker="D", label=f"Densidad = {d}")

    plt.title("Diferencia Promedio de Colores respecto al Óptimo (WP - BT)")
    plt.xlabel("Número de Vértices (N)")
    plt.ylabel("Colores extra utilizados por Welsh-Powell")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{carpeta_salida}/3_diferencia_respecto_optimo.png", dpi=300)
    plt.close()

    # --- GRÁFICA 4: Porcentaje de soluciones óptimas ---
    plt.figure(figsize=(8, 5))
    for d in densidades:
        xs_opt = [n for n in tamanos if resumen[(n, d)]["pct_opt"] is not None]
        ys_opt = [resumen[(n, d)]["pct_opt"] for n in xs_opt]
        plt.plot(xs_opt, ys_opt, marker="^", label=f"Densidad = {d}")

    plt.title("Porcentaje de Soluciones Óptimas alcanzadas por Welsh-Powell")
    plt.xlabel("Número de Vértices (N)")
    plt.ylabel("% de grafos donde Welsh-Powell igualó al óptimo")
    plt.ylim(0, 105)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{carpeta_salida}/4_porcentaje_optimos.png", dpi=300)
    plt.close()

    print(f"Gráficas generadas en '{carpeta_salida}/'")
