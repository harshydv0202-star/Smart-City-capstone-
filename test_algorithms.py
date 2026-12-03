import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import pytest
from graph import CityGraph
from algorithms import dijkstra, bellman_ford, INF


def test_known_route():
    g = CityGraph()
    g.add_road("A", "B", 1); g.add_road("B", "C", 2); g.add_road("A", "C", 10)
    assert dijkstra(g, "A", "C")[1] == ["A", "B", "C"]
    assert bellman_ford(g, "A", "C")[0]["C"] == 3


def test_algorithms_agree():
    for seed in range(5):
        g = CityGraph.random_city(200, seed=seed)
        assert dijkstra(g, 0)[0] == bellman_ford(g, 0)[0]


def test_unreachable():
    g = CityGraph(); g.add_road("A", "B", 1); g.add_location("Z")
    assert dijkstra(g, "A")[0]["Z"] == INF


def test_negative_cycle():
    g = CityGraph(directed=True)
    g.add_road("A", "B", 1); g.add_road("B", "C", -3); g.add_road("C", "A", 1)
    with pytest.raises(ValueError):
        bellman_ford(g, "A")
