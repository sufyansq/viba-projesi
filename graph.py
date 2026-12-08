import random
import math

def create_graph():
    return {}


def add_node(graph, node):
    if node not in graph:
        graph[node] = {}

def validate_weight(weight):
    if isinstance(weight, bool) or not isinstance(weight, (int, float)):
        raise ValueError(f"Ağırlık sayı olmalıdır, verilen: {weight!r}")
    if not math.isfinite(weight):
        raise ValueError(f"Ağırlık sonlu bir sayı olmalıdır, verilen: {weight}")
    if weight < 0:
        raise ValueError(f"Negatif ağırlık kabul edilmez (gecikme >= 0 olmalı), verilen: {weight}")

def check_node_exists(graph, node):
    if node not in graph:
        raise ValueError(
            f"'{node}' adında bir yönlendirici ağda yok. "
            f"Mevcut düğümler: {', '.join(get_nodes(graph))}"
        )

def add_edge(graph, u, v, weight):
    if u == v:
        raise ValueError(f"Bir yönlendirici kendine bağlanamaz: {u}")
    validate_weight(weight)
    add_node(graph, u)
    add_node(graph, v)
    graph[u][v] = weight
    graph[v][u] = weight

def get_nodes(graph):
    return sorted(graph.keys(), key=lambda n: (len(n), n))

def create_sample_network():
    g = create_graph()
    links = [
        ("R1", "R2", 4), ("R1", "R3", 2), ("R2", "R3", 1),
        ("R2", "R4", 5), ("R3", "R5", 8), ("R3", "R6", 10),
        ("R4", "R5", 2), ("R4", "R7", 6), ("R5", "R6", 2),
        ("R5", "R8", 6), ("R6", "R9", 3), ("R7", "R8", 3),
        ("R7", "R10", 9), ("R8", "R9", 1), ("R8", "R10", 5),
        ("R9", "R10", 2),
    ]
    for u, v, w in links:
        add_edge(g, u, v, w)
    return g

def create_book_example():
    g = create_graph()
    links = [
        ("A", "B", 1), ("A", "D", 4), ("B", "C", 3), ("B", "D", 2),
        ("B", "E", 3), ("C", "F", 2), ("C", "G", 6), ("D", "E", 1),
        ("E", "F", 4), ("E", "G", 6),
    ]
    for u, v, w in links:
        add_edge(g, u, v, w)
    return g

def print_graph(graph):
    for node in get_nodes(graph):
        print(node, "->", graph[node])


def is_symmetric(graph):
    for u in graph:
        for v in graph[u]:
            if graph[v].get(u) != graph[u][v]:
                return False
    return True

def generate_random_graph(n, seed=None, extra_edges=None):
    if isinstance(n, bool) or not isinstance(n, int) or n < 2:
        raise ValueError(f"Düğüm sayısı en az 2 olan bir tam sayı olmalıdır, verilen: {n!r}")

    rng = random.Random(seed)
    g = create_graph()
    nodes = [f"R{i}" for i in range(1, n + 1)]
    for node in nodes:
        add_node(g, node)

    for i in range(1, n):
        j = rng.randrange(i)
        add_edge(g, nodes[i], nodes[j], rng.randint(1, 10))

    if extra_edges is None:
        extra_edges = n
    for _ in range(extra_edges):
        u, v = rng.sample(nodes, 2)
        if v not in g[u]:
            add_edge(g, u, v, rng.randint(1, 10))

    return g


if __name__ == "__main__":
    for name, net in [("Örnek ağ", create_sample_network()),
                      ("Kitap örneği", create_book_example())]:
        edges = sum(len(neigh) for neigh in net.values()) // 2
        print(f"--- {name}: {len(net)} düğüm, {edges} bağlantı ---")
        print_graph(net)
        print("Çift yönlü mü?", is_symmetric(net))
        print()