"""Bellman-Ford ile en kısa yol hesabı."""

from graph import check_node_exists


def bellman_ford(graph, source, target):
    """En kısa yolu ve toplam maliyeti (path, cost) olarak döndürür."""
    check_node_exists(graph, source)
    check_node_exists(graph, target)

    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[source] = 0

    # Her yönlü bağlantıyı bir kenar olarak al.
    edges = [(u, v, weight) for u in graph for v, weight in graph[u].items()]

    # En fazla V-1 tur gevşetme yap.
    for _ in range(len(graph) - 1):
        changed = False
        for u, v, weight in edges:
            if distances[u] == float("inf"):
                continue
            new_distance = distances[u] + weight
            if new_distance < distances[v]:
                distances[v] = new_distance
                previous[v] = u
                changed = True
        if not changed:
            break

    # Kaynaktan erişilebilen negatif ağırlıklı döngüleri kontrol et.
    for u, v, weight in edges:
        if distances[u] != float("inf") and distances[u] + weight < distances[v]:
            raise ValueError("Graf kaynak düğümden erişilebilen negatif ağırlıklı döngü içeriyor.")

    if source == target:
        return [source], 0
    if distances[target] == float("inf"):
        return [], float("inf")

    # Hedeften kaynağa doğru yolu geri oluştur.
    path = []
    current = target
    while current is not None:
        path.append(current)
        if current == source:
            break
        current = previous[current]
    path.reverse()
    return path, distances[target]
