"""Ağ topolojisini NetworkX ve Matplotlib ile çizer; bulunan yolu renkli gösterir.

NetworkX yalnızca çizim için kullanılır, en kısa yol hesabı yapılmaz.
"""

import matplotlib

import networkx as nx

from graph import get_nodes

NODE_COLOR = "#cfd8e3"
PATH_COLOR = "#d62728"
EDGE_COLOR = "#9aa5b1"
ENDPOINT_COLORS = {"source": "#2ca02c", "target": "#ff7f0e"}


def to_networkx(graph):
    """Sözlük biçimindeki ağı çizim için NetworkX grafına çevirir."""
    g = nx.Graph()
    for node in get_nodes(graph):
        g.add_node(node)
    for u in graph:
        for v, weight in graph[u].items():
            g.add_edge(u, v, weight=weight)
    return g


def can_show():
    """Etkileşimli bir Matplotlib penceresi açılabiliyor mu?"""
    return matplotlib.get_backend().lower() not in ("agg", "pdf", "svg", "ps", "cairo", "template")


def _format_weight(weight):
    return f"{weight:g}"


def draw_network(graph, path=None, cost=None, title=None, save_path=None,
                 show=True, seed=7):
    """Ağı çizer. path verilirse yol kırmızıyla, uç noktalar ayrı renkle gösterilir.

    save_path verilirse PNG olarak kaydedilir; show=True ise pencere açılır.
    """
    if not show:
        matplotlib.use("Agg", force=True)
    import matplotlib.pyplot as plt

    show = show and can_show()

    g = to_networkx(graph)
    n = g.number_of_nodes()
    k = 1.6 / max(n, 1) ** 0.5
    pos = nx.spring_layout(g, seed=seed, k=k, iterations=200, weight=None)

    path = path or []
    path_edges = {frozenset(edge) for edge in zip(path, path[1:])}
    on_path = [e for e in g.edges() if frozenset(e) in path_edges]
    off_path = [e for e in g.edges() if frozenset(e) not in path_edges]

    fig, ax = plt.subplots(figsize=(10, 7))
    nx.draw_networkx_edges(g, pos, edgelist=off_path, width=1.4,
                           edge_color=EDGE_COLOR, ax=ax)
    if on_path:
        nx.draw_networkx_edges(g, pos, edgelist=on_path, width=4,
                               edge_color=PATH_COLOR, ax=ax)

    colors = []
    for node in g.nodes():
        if path and node == path[0]:
            colors.append(ENDPOINT_COLORS["source"])
        elif path and node == path[-1]:
            colors.append(ENDPOINT_COLORS["target"])
        elif node in path:
            colors.append("#f4a6a6")
        else:
            colors.append(NODE_COLOR)

    node_size = 1500 if n <= 15 else 700
    font_size = 11 if n <= 15 else 8
    nx.draw_networkx_nodes(g, pos, node_color=colors, node_size=node_size,
                           edgecolors="#333333", linewidths=1.2, ax=ax)
    nx.draw_networkx_labels(g, pos, font_size=font_size, font_weight="bold", ax=ax)

    edge_labels = {(u, v): _format_weight(d["weight"]) for u, v, d in g.edges(data=True)}
    nx.draw_networkx_edge_labels(
        g, pos, edge_labels=edge_labels, font_size=font_size - 1,
        bbox={"boxstyle": "round,pad=0.15", "fc": "white", "ec": "none", "alpha": 0.9},
        ax=ax)

    if title is None:
        title = "Ağ topolojisi (kenar ağırlığı = gecikme, ms)"
        if path:
            title = f"En kısa yol: {' → '.join(path)}"
            if cost is not None:
                title += f"  (toplam {_format_weight(cost)} ms)"
    ax.set_title(title, fontsize=13)
    ax.set_axis_off()
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=160)
    if show:
        plt.show()
    plt.close(fig)
