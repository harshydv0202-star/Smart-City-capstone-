"""City road network: locations are vertices, roads are weighted edges."""
import random
from collections import defaultdict


class CityGraph:
    def __init__(self, directed=False):
        self.directed = directed
        self.adj = defaultdict(list)  # node -> [(neighbor, weight)]
        self.nodes = set()

    def add_location(self, name):
        self.nodes.add(name)

    def add_road(self, u, v, weight):
        self.nodes.update((u, v))
        self.adj[u].append((v, weight))
        if not self.directed:
            self.adj[v].append((u, weight))

    def edges(self):
        for u in self.adj:
            for v, w in self.adj[u]:
                yield u, v, w

    @staticmethod
    def random_city(n, extra_edges_factor=3, seed=None, max_weight=20):
        """Connected random graph with n locations (~ n*factor roads)."""
        rnd = random.Random(seed)
        g = CityGraph()
        for i in range(n):
            g.add_location(i)
        for i in range(1, n):  # spanning tree guarantees connectivity
            g.add_road(i, rnd.randrange(i), rnd.randint(1, max_weight))
        for _ in range(n * (extra_edges_factor - 1)):
            u, v = rnd.randrange(n), rnd.randrange(n)
            if u != v:
                g.add_road(u, v, rnd.randint(1, max_weight))
        return g
