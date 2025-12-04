from graph import Graph
from bidirectional_dijkstra import bidirectional_dijkstra

g = Graph()

# Build graph
g.add_edge("A", "B", 1)
g.add_edge("B", "C", 1)
g.add_edge("C", "D", 1)

# Add terminal node with no outgoing edges
g.add_node("D")

dist, path = bidirectional_dijkstra(g, "A", "D")

print("Shortest distance:", dist)
print("Path:", path)
