"""Demostración de escritorio. Ejecutar: python interfaz.py"""
import queue
import random
import threading
import time
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from algoritmos.backtracking import backtracking_detallado
from algoritmos.welsh_powell import welsh_powell
from generador import generar_grafo, calcular_densidad_real
from grafo import crear_grafo, agregar_arista, validar_coloreo
from visualizacion import comparar_coloreos, visualizar_grafo

BG = "#f4f7f8"
INK = "#19313b"
TEAL = "#087f8c"


def grafo_corona():
    grafo = crear_grafo(6)
    for u, v in [(0, 3), (0, 5), (1, 2), (1, 4), (2, 5), (3, 4)]:
        agregar_arista(grafo, u, v)
    return grafo


def resolver(grafo, limite=5.0):
    """Mide solo algoritmos. Validacion y dibujo fuera del cronometro."""
    inicio = time.perf_counter()
    kwp, wp = welsh_powell(grafo)
    twp = (time.perf_counter() - inicio) * 1000
    inicio = time.perf_counter()
    bt = backtracking_detallado(grafo, limite_segundos=limite)
    tbt = (time.perf_counter() - inicio) * 1000
    if not validar_coloreo(grafo, wp) or kwp != len(set(wp.values())):
        raise ValueError("Welsh-Powell produjo un coloreo invalido.")
    if not bt["timeout"]:
        cb = bt["coloreo"]
        if (not validar_coloreo(grafo, cb)
                or bt["numero_colores"] != len(set(cb.values()))):
            raise ValueError("Backtracking produjo un coloreo invalido.")
        if bt["numero_colores"] > kwp:
            raise ValueError("Inconsistencia con el optimo.")
    return bt, tbt, kwp, wp, twp


class Aplicacion:
    def __init__(self, root):
        self.root = root
        root.title("Grupo 6 · Comparador de coloreo de grafos")
        root.geometry("1160x760")
        root.minsize(900, 650)
        root.configure(bg=BG)
        self.fig = None
        self.canvas = None
        self.cola = queue.Queue()
        self.ocupado = False
        style = ttk.Style(root)
        style.theme_use("clam")
        style.configure("TFrame", background=BG)
        style.configure("TLabel", background=BG, foreground=INK, font=("Segoe UI", 10))
        style.configure("TLabelframe", background=BG, foreground=INK)
        style.configure("TLabelframe.Label", background=BG, foreground=TEAL, font=("Segoe UI", 11, "bold"))
        style.configure("TRadiobutton", background=BG, foreground=INK, font=("Segoe UI", 10))
        style.configure("TButton", padding=(12, 8), font=("Segoe UI", 10))
        style.configure("Accent.TButton", background=TEAL, foreground="white", font=("Segoe UI", 11, "bold"))
        style.map("Accent.TButton", background=[("disabled", "#899ba0"), ("active", "#096873")])
        header = tk.Frame(root, bg=INK, padx=18, pady=7)
        header.pack(fill="x")
        tk.Label(header, text="COLOREO DE GRAFOS", font=("Segoe UI", 20, "bold"), bg=INK, fg="white").pack(anchor="w")
        tk.Label(header, text="Grupo 6  |  Backtracking exacto vs. Welsh-Powell voraz", font=("Segoe UI", 11), bg=INK, fg="#bfe1e5").pack(anchor="w")
        cuerpo = ttk.Frame(root, padding=9)
        cuerpo.pack(fill="both", expand=True)
        controles = ttk.LabelFrame(cuerpo, text=" 1. Configura el grafo ", padding=7)
        controles.pack(fill="x")
        self.tipo = tk.StringVar(value="corona")
        self.n = tk.StringVar(value="10")
        self.d = tk.DoubleVar(value=50)
        self.semilla = tk.StringVar(value="42")
        opciones = ttk.Frame(controles)
        opciones.pack(side="left", padx=(0, 18))
        ttk.Radiobutton(opciones, text="Grafo corona (contraejemplo)", variable=self.tipo, value="corona", command=self.cambiar_tipo).pack(anchor="w")
        ttk.Radiobutton(opciones, text="Grafo aleatorio", variable=self.tipo, value="aleatorio", command=self.cambiar_tipo).pack(anchor="w", pady=(5, 0))
        entradas = ttk.Frame(controles)
        entradas.pack(side="left", fill="x", expand=True)
        ttk.Label(entradas, text="Vértices (2 a 30)").grid(row=0, column=0, sticky="w")
        self.spin = ttk.Spinbox(entradas, from_=2, to=30, textvariable=self.n, width=10)
        self.spin.grid(row=1, column=0, sticky="w", padx=(0, 12))
        self.lbl_d = ttk.Label(entradas, text="Densidad objetivo: 50 %")
        self.lbl_d.grid(row=0, column=1, sticky="w")
        self.scale = ttk.Scale(entradas, from_=0, to=100, variable=self.d, command=self.cambiar_densidad, length=175)
        self.scale.grid(row=1, column=1, sticky="ew", padx=(0, 12))
        ttk.Label(entradas, text="Semilla (opcional)").grid(row=0, column=2, sticky="w")
        self.entry = ttk.Entry(entradas, textvariable=self.semilla, width=12)
        self.entry.grid(row=1, column=2, sticky="w")
        entradas.columnconfigure(1, weight=1)
        self.btn = ttk.Button(controles, text="Comparar algoritmos", style="Accent.TButton", command=self.comparar)
        self.btn.pack(side="right", padx=(14, 0))
        self.ayuda = ttk.Label(cuerpo, text="El grafo corona permite comprobar la limitación de la heurística.", wraplength=1020)
        self.ayuda.pack(anchor="w", pady=(7, 5))
        self.info = ttk.Label(cuerpo, text="", font=("Segoe UI", 11, "bold"))
        self.info.pack(anchor="w", pady=(0, 5))
        resultados = ttk.LabelFrame(cuerpo, text=" 2. Resultados de la comparación ", padding=8)
        resultados.pack(fill="x")
        self.tabla = ttk.Treeview(resultados, columns=("alg", "colores", "tiempo", "validez", "optimo"), show="headings", height=2)
        for key, label, ancho in [("alg", "Algoritmo", 210), ("colores", "Colores", 80), ("tiempo", "Tiempo (ms)", 115), ("validez", "Coloreo válido", 120), ("optimo", "Optimalidad", 170)]:
            self.tabla.heading(key, text=label)
            self.tabla.column(key, width=ancho, anchor="w" if key == "alg" else "center")
        self.tabla.pack(fill="x")
        self.mensaje = ttk.Label(resultados, text="", font=("Segoe UI", 10, "bold"), wraplength=1000)
        self.mensaje.pack(anchor="w", pady=(7, 0))
        self.panel = ttk.LabelFrame(cuerpo, text=" 3. Visualización del mismo grafo ", padding=4)
        pie = ttk.Frame(cuerpo)
        pie.pack(side="bottom", fill="x", pady=(4, 0))
        self.estado = ttk.Label(pie, text="Listo. Los tiempos individuales pueden variar.")
        self.estado.pack(side="left")
        self.guardar = ttk.Button(pie, text="Guardar imagen", command=self.guardar_imagen, state="disabled")
        self.guardar.pack(side="right")
        self.panel.pack(fill="both", expand=True, pady=(5, 0))
        self.cambiar_tipo()
        root.after(100, self.comparar)

    def cambiar_densidad(self, _=None):
        self.lbl_d.configure(text=f"Densidad objetivo: {round(self.d.get())} %")

    def cambiar_tipo(self):
        corona = self.tipo.get() == "corona"
        estado = "disabled" if corona else "normal"
        for widget in (self.spin, self.scale, self.entry):
            widget.configure(state=estado)
        self.ayuda.configure(text="Grafo corona: 6 vértices, 6 aristas. El óptimo es 2 colores." if corona else
            "La densidad es una probabilidad de conexión. Deja la semilla vacía para generar un grafo nuevo.")

    def comparar(self):
        if self.ocupado:
            return
        try:
            if self.tipo.get() == "corona":
                grafo = grafo_corona()
                detalle = "Grafo corona"
            else:
                n = int(self.n.get())
                if not 2 <= n <= 30:
                    raise ValueError("Ingresa entre 2 y 30 vértices.")
                d = round(self.d.get()) / 100
                sem = self.semilla.get().strip()
                semilla = int(sem) if sem else random.SystemRandom().randrange(2**31)
                grafo = generar_grafo(n, d, semilla)
                detalle = f"Aleatorio · objetivo {d:.0%} · semilla {semilla}"
        except ValueError as exc:
            messagebox.showerror("Datos incorrectos", str(exc), parent=self.root)
            return
        self.ocupado = True
        self.btn.configure(state="disabled")
        self.guardar.configure(state="disabled")
        self.estado.configure(text="Ejecutando algoritmos… límite de Backtracking: 5 s de búsqueda.")
        def tarea():
            try:
                self.cola.put((grafo, detalle, resolver(grafo), None))
            except Exception as exc:
                self.cola.put((grafo, detalle, None, exc))
        threading.Thread(target=tarea, daemon=True).start()
        self.root.after(50, self.recibir)

    def recibir(self):
        try:
            grafo, detalle, resultado, error = self.cola.get_nowait()
        except queue.Empty:
            self.root.after(50, self.recibir)
            return
        self.ocupado = False
        self.btn.configure(state="normal")
        if error:
            self.estado.configure(text="No se pudo completar la comparación.")
            if self.fig is not None:
                self.guardar.configure(state="normal")
            messagebox.showerror("Error", str(error), parent=self.root)
            return
        try:
            self.mostrar(grafo, detalle, resultado)
        except Exception as exc:
            self.estado.configure(text="Error al visualizar los resultados.")
            messagebox.showerror("Error de visualización", str(exc), parent=self.root)

    def mostrar(self, grafo, detalle, resultado):
        bt, tbt, kwp, wp, twp = resultado
        timeout = bt["timeout"]
        kbt = bt["numero_colores"]
        delta = max(map(len, grafo.values()), default=0)
        m = sum(map(len, grafo.values())) // 2
        self.info.configure(text=f"{detalle}  |  Vértices: {len(grafo)}  |  Aristas: {m}  |  Densidad real: {calcular_densidad_real(grafo):.1%}  |  Δ: {delta}")
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        self.tabla.insert("", "end", values=("Backtracking", "—" if timeout else kbt, f"{tbt:.4f}", "Sin resultado" if timeout else "Sí", "No comprobada" if timeout else "Exacta"))
        self.tabla.insert("", "end", values=("Welsh-Powell", kwp, f"{twp:.4f}", "Sí", "No comprobada" if timeout else ("Óptima" if kwp == kbt else "No óptima")))
        if timeout:
            texto = "Backtracking agotó el límite; no se puede confirmar el óptimo ni la diferencia."
            fig = visualizar_grafo(grafo, wp, titulo="Welsh-Powell (Backtracking sin resultado)", devolver_figura=True)
        else:
            diferencia = kwp - kbt
            texto = "Ambos alcanzaron el óptimo." if diferencia == 0 else f"Welsh-Powell usó {diferencia} color(es) adicional(es) respecto al óptimo."
            fig = comparar_coloreos(grafo, bt["coloreo"], wp, devolver_figura=True)
        self.mensaje.configure(text=texto + f"  Cota Δ + 1: {delta + 1} colores.")
        if self.canvas is not None:
            self.canvas.get_tk_widget().destroy()
            self.fig.clear()
        self.fig = fig
        fig.set_layout_engine(None)

        for ax in fig.axes:
            ax.set_aspect("equal", adjustable="box")
            ax.margins(0.12)
            ax.set_title(
                ax.get_title().replace("\n", " | "),
                fontsize=10, pad=5
            )

        self.canvas = FigureCanvasTkAgg(fig, master=self.panel)
        widget = self.canvas.get_tk_widget()
        widget.configure(width=600, height=200)
        widget.pack(fill="both", expand=True)

        def ajustar(event=None):
            alto = max(fig.bbox.height, 1)
            margen = 30 * fig.dpi / 72
            fig.subplots_adjust(
                left=0.04,
                right=0.96,
                bottom=0.08,
                top=1-min(0.48, margen/alto),
                wspace=0.14
            )

        self.canvas.mpl_connect("resize_event", ajustar)
        ajustar()
        self.canvas.draw_idle()
        self.guardar.configure(state="normal")
        self.estado.configure(text="Comparación terminada. Los tiempos excluyen generación, validación y dibujo.")

    def guardar_imagen(self):
        if self.fig is None:
            return
        ruta = filedialog.asksaveasfilename(parent=self.root, defaultextension=".png", filetypes=[("Imagen PNG", "*.png"), ("PDF", "*.pdf")], initialfile="comparacion_grafos.png")
        if ruta:
            try:
                self.fig.savefig(ruta, dpi=200, bbox_inches="tight")
                self.estado.configure(text="Imagen guardada correctamente.")
            except OSError as exc:
                messagebox.showerror("Error al guardar", str(exc), parent=self.root)


def main():
    root = tk.Tk()
    Aplicacion(root)
    root.mainloop()


if __name__ == "__main__":
    main()
