from graph import CityGraph
from algorithms import dijkstra, bellman_ford


def demo_city():
    g = CityGraph()
    roads = [("Airport", "Downtown", 12), ("Airport", "Mall", 7),
             ("Mall", "Downtown", 4), ("Downtown", "University", 6),
             ("Mall", "Stadium", 9), ("Stadium", "University", 3),
             ("University", "Hospital", 5), ("Downtown", "Hospital", 10)]
    for u, v, w in roads:
        g.add_road(u, v, w)
    return g


if __name__ == "__main__":
    g = demo_city()
    src, dst = "Airport", "Hospital"
    for name, fn in (("Dijkstra", dijkstra), ("Bellman-Ford", bellman_ford)):
        dist, path = fn(g, src, dst)
        print(f"{name}: {' -> '.join(path)} (cost {dist[dst]})")
