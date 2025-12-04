import heapq

def dijkstra(graph, source, target):
    dist = {node: float("inf") for node in graph.nodes()}
    parent = {node: None for node in graph.nodes()}
    dist[source] = 0

    pq = [(0, source)]

    while pq:
        curr_dist, u = heapq.heappop(pq)

        if u == target:
            break

        if curr_dist > dist[u]:
            continue

        for v, w in graph.neighbors(u):
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))

    # reconstruct shortest path
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()

    return dist[target], path
