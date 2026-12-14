import os
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import networkx as nx
from grafo import validar_coloreo


# Paleta de colores bien diferenciados para los vértices
PALETA_COLORES = [
    "#FF6B6B",  # Rojo coral
    "#4ECDC4",  # Turquesa
    "#FFE66D",  # Amarillo
    "#5C7CFA",  # Azul índigo
    "#51CF66",  # Verde menta
    "#FF922B",  # Naranja
    "#CC5DE8",  # Violeta
    "#20C997",  # Verde agua
    "#F06595",  # Rosa
    "#94D82D",  # Lima
    "#339AF0",  # Azul cielo
    "#ADB5BD",  # Gris neutro
]


def _construir_nx_graph(grafo):
    """Convierte el diccionario de lista de adyacencia a un objeto nx.Graph."""
    G = nx.Graph()
    for u, vecinos in grafo.items():
        G.add_node(u)
        for v in vecinos:
            G.add_edge(u, v)
    return G


def _obtener_color_hex(indice_color):
    """Asigna un color hexadecimal a partir del índice numérico del coloreo."""
    if indice_color < len(PALETA_COLORES):
        return PALETA_COLORES[indice_color]
    cmap = plt.get_cmap("tab20")
    rgba = cmap(indice_color % 20)
    return "#{:02x}{:02x}{:02x}".format(
        int(rgba[0] * 255), int(rgba[1] * 255), int(rgba[2] * 255)
    )


def visualizar_grafo(
    grafo,
    coloreo,
    titulo="Grafo Coloreado",
    ruta_guardado=None,
    mostrar=True,
    semilla_layout=42,
    devolver_figura=False,
):
    """Visualiza el grafo con los colores asignados en diccionario {vertice: color}.

    Parámetros:
        grafo (dict): Lista de adyacencia {vertice: [vecinos]}.
        coloreo (dict): Asignación {vertice: indice_color}.
        titulo (str): Título del gráfico.
        ruta_guardado (str, optional): Ruta PNG/PDF para guardar la figura.
        mostrar (bool): Si es True, abre la ventana gráfica con plt.show().
        semilla_layout (int): Semilla para que la posición de nodos sea fija.
        devolver_figura (bool): Devuelve una Figure sin abrir una ventana.
    """
    if not grafo:
        print("El grafo está vacío; no hay nodos para visualizar.")
        return

    if not validar_coloreo(grafo, coloreo):
        raise ValueError("El coloreo proporcionado no es válido para este grafo.")

    G = _construir_nx_graph(grafo)
    pos = nx.spring_layout(G, seed=semilla_layout)

    nodos = list(G.nodes())
    colores_nodos = [_obtener_color_hex(coloreo[u]) for u in nodos]
    num_colores = len(set(coloreo.values()))

    if devolver_figura:
        fig = Figure(figsize=(7, 5))
        ax = fig.subplots()
    else:
        fig, ax = plt.subplots(figsize=(7, 5))
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color="#868E96", width=1.5, alpha=0.8)
    nx.draw_networkx_nodes(
        G,
        pos,
        nodelist=nodos,
        node_color=colores_nodos,
        node_size=650,
        edgecolors="#212529",
        linewidths=1.5,
        ax=ax,
    )
    nx.draw_networkx_labels(
        G, pos, font_size=10, font_weight="bold", font_color="#111111", ax=ax
    )

    ax.set_title(f"{titulo}\n(Colores utilizados: {num_colores})", fontsize=12, fontweight="bold")
    ax.axis("off")
    fig.tight_layout()

    if ruta_guardado:
        carpeta = os.path.dirname(ruta_guardado)
        if carpeta:
            os.makedirs(carpeta, exist_ok=True)
        fig.savefig(ruta_guardado, dpi=200, bbox_inches="tight")

    # Una interfaz puede incrustar la figura sin abrir otra ventana.
    if devolver_figura:
        return fig

    if mostrar:
        plt.show()
    else:
        plt.close(fig)


def comparar_coloreos(
    grafo,
    coloreo_bt,
    coloreo_wp,
    ruta_guardado=None,
    mostrar=True,
    semilla_layout=42,
    devolver_figura=False,
):
    """Dibuja lado a lado el coloreo de Backtracking vs. Welsh-Powell
    usando exactamente las mismas coordenadas de nodos para facilitar la comparación.
    Con devolver_figura=True, devuelve una Figure sin abrir una ventana."""
    if not grafo:
        print("El grafo está vacío; no hay nodos para visualizar.")
        return

    if not validar_coloreo(grafo, coloreo_bt) or not validar_coloreo(grafo, coloreo_wp):
        raise ValueError("Uno de los coloreos proporcionados no es válido.")

    G = _construir_nx_graph(grafo)
    pos = nx.spring_layout(G, seed=semilla_layout)
    nodos = list(G.nodes())

    if devolver_figura:
        fig = Figure(figsize=(12, 5))
        axes = fig.subplots(1, 2)
    else:
        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    configuraciones = [
        (axes[0], coloreo_bt, "Backtracking (Óptimo Exacto)"),
        (axes[1], coloreo_wp, "Heurística de Welsh-Powell"),
    ]

    for ax, col, subtitulo in configuraciones:
        colores_nodos = [_obtener_color_hex(col[u]) for u in nodos]
        num_colores = len(set(col.values()))

        nx.draw_networkx_edges(G, pos, ax=ax, edge_color="#868E96", width=1.5, alpha=0.8)
        nx.draw_networkx_nodes(
            G,
            pos,
            nodelist=nodos,
            node_color=colores_nodos,
            node_size=650,
            edgecolors="#212529",
            linewidths=1.5,
            ax=ax,
        )
        nx.draw_networkx_labels(
            G, pos, font_size=10, font_weight="bold", font_color="#111111", ax=ax
        )
        ax.set_title(f"{subtitulo}\nColores: {num_colores}", fontsize=11, fontweight="bold")
        ax.axis("off")

    fig.tight_layout()

    if ruta_guardado:
        carpeta = os.path.dirname(ruta_guardado)
        if carpeta:
            os.makedirs(carpeta, exist_ok=True)
        fig.savefig(ruta_guardado, dpi=200, bbox_inches="tight")

    # Una interfaz puede incrustar la figura sin abrir otra ventana.
    if devolver_figura:
        return fig

    if mostrar:
        plt.show()
    else:
        plt.close(fig)
