import heapq

from graph import check_node_exists


def dijkstra_core(graph, source, target=None):
    check_node_exists(graph, source)
    if target is not None:
        check_node_exists(graph, target)

    dist = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    dist[source] = 0
    queue = [(0, source)]

    while queue:
        d, u = heapq.heappop(queue)
        if d > dist[u]:
            continue
        if u == target:
            break
        for v, w in graph[u].items():
            new_dist = d + w
            if new_dist < dist[v]:
                dist[v] = new_dist
                previous[v] = u
                heapq.heappush(queue, (new_dist, v))

    return dist, previous



def build_path(previous, target):
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = previous[node]
    path.reverse()
    return path



def dijkstra(graph, source, target):
    dist, previous = dijkstra_core(graph, source, target)
    if dist[target] == float("inf"):
        return [], float("inf")
    return build_path(previous, target), dist[target]