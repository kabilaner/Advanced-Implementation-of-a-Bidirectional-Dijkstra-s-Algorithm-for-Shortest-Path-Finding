import time
from graph import Graph
from dijkstra import dijkstra
from bidirectional_dijkstra import bidirectional_dijkstra

def benchmark():
    g = Graph()

    # build large test graph
    for i in range(1, 2000):
        g.add_edge(i, i + 1, 1)
        if i % 5 == 0:
            g.add_edge(i, i + 10, 3)

    source = 1
    target = 1800

    print("Running Standard Dijkstra...")
    t1 = time.time()
    d1, p1 = dijkstra(g, source, target)
    t2 = time.time()
    print("Distance =", d1, "Time =", t2 - t1)

    print("\nRunning Bidirectional Dijkstra...")
    t1 = time.time()
    d2, p2 = bidirectional_dijkstra(g, source, target)
    t2 = time.time()
    print("Distance =", d2, "Time =", t2 - t1)
