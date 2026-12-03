import time
from graph import CityGraph
from algorithms import dijkstra, bellman_ford


def timeit(fn, g, src, repeats=3):
    best = float("inf")
    for _ in range(repeats):
        t = time.perf_counter()
        fn(g, src)
        best = min(best, time.perf_counter() - t)
    return best * 1000  # ms


def run(sizes=(100, 500, 1000, 2000)):
    rows = []
    print(f"{'Nodes':>7}{'Edges':>9}{'Dijkstra(ms)':>15}{'BellmanFord(ms)':>18}{'Speedup':>9}")
    for n in sizes:
        g = CityGraph.random_city(n, seed=42)
        e = sum(len(v) for v in g.adj.values()) // 2
        d, b = timeit(dijkstra, g, 0), timeit(bellman_ford, g, 0)
        assert dijkstra(g, 0)[0] == bellman_ford(g, 0)[0]
        rows.append((n, e, d, b))
        print(f"{n:>7}{e:>9}{d:>15.2f}{b:>18.2f}{b/d:>8.1f}x")
    return rows


if __name__ == "__main__":
    rows = run()
    try:
        import matplotlib.pyplot as plt
        plt.plot([r[0] for r in rows], [r[2] for r in rows], "o-", label="Dijkstra")
        plt.plot([r[0] for r in rows], [r[3] for r in rows], "s-", label="Bellman-Ford")
        plt.xlabel("Locations (V)"); plt.ylabel("Time (ms)")
        plt.title("Shortest-path performance"); plt.legend(); plt.grid(True)
        plt.savefig("benchmark.png", dpi=150)
        print("Saved benchmark.png")
    except ImportError:
        print("(install matplotlib to save a chart)")
