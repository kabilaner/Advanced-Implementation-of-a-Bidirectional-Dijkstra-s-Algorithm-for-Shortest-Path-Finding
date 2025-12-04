from collections import defaultdict

class Graph:
    def __init__(self):
        self.adj = defaultdict(list)
        self.all_nodes = set()

    def add_node(self, u):
        self.all_nodes.add(u)

    def add_edge(self, u, v, w):
        self.adj[u].append((v, w))
        self.all_nodes.add(u)
        self.all_nodes.add(v)

    def nodes(self):
        return list(self.all_nodes)

    def neighbors(self, u):
        return self.adj[u]
