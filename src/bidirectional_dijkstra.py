import heapq

def bidirectional_dijkstra(graph, source, target):
    # Distances
    dist_f = {node: float("inf") for node in graph.nodes()}
    dist_b = {node: float("inf") for node in graph.nodes()}

    # Parents (for path reconstruction)
    parent_f = {node: None for node in graph.nodes()}
    parent_b = {node: None for node in graph.nodes()}

    # Initialization
    dist_f[source] = 0
    dist_b[target] = 0

    pq_f = [(0, source)]
    pq_b = [(0, target)]

    visited_f = set()
    visited_b = set()

    best_distance = float("inf")
    meeting_node = None

    # Main loop
    while pq_f and pq_b:
        # ---- FORWARD DIJKSTRA STEP ----
        if pq_f:
            d, u = heapq.heappop(pq_f)
            if u in visited_f:
                continue
            visited_f.add(u)

            if u in visited_b:
                # meeting point found
                total = dist_f[u] + dist_b[u]
                if total < best_distance:
                    best_distance = total
                    meeting_node = u

            for v, w in graph.neighbors(u):
                if dist_f[u] + w < dist_f[v]:
                    dist_f[v] = dist_f[u] + w
                    parent_f[v] = u
                    heapq.heappush(pq_f, (dist_f[v], v))

        # ---- BACKWARD DIJKSTRA STEP ----
        if pq_b:
            d, u = heapq.heappop(pq_b)
            if u in visited_b:
                continue
            visited_b.add(u)

            if u in visited_f:
                total = dist_f[u] + dist_b[u]
                if total < best_distance:
                    best_distance = total
                    meeting_node = u

            # Reverse traversal: simulate incoming edges!
            for x in graph.nodes():
                for v, w in graph.neighbors(x):
                    if v == u:   # incoming edge x → u
                        if dist_b[u] + w < dist_b[x]:
                            dist_b[x] = dist_b[u] + w
                            parent_b[x] = u
                            heapq.heappush(pq_b, (dist_b[x], x))

    if meeting_node is None:
        return float("inf"), []

    # reconstruct full path
    path_forward = []
    node = meeting_node
    while node is not None:
        path_forward.append(node)
        node = parent_f[node]
    path_forward.reverse()

    path_backward = []
    node = parent_b[meeting_node]
    while node is not None:
        path_backward.append(node)
        node = parent_b[node]

    final_path = path_forward + path_backward
    return best_distance, final_path
