import pytest
import networkx as nx

from src.map_loader import load_map
from src.dijkstra import dijkstra


def create_test_graph():
    graph = nx.MultiDiGraph()

    graph.add_node("S", x=0.0, y=0.0)
    graph.add_node("A", x=0.0005, y=0.0)
    graph.add_node("B", x=0.0, y=0.0005)
    graph.add_node("G", x=0.0005, y=0.0005)

    graph.add_edge("S", "A", length=100)
    graph.add_edge("A", "G", length=100)
    graph.add_edge("S", "B", length=200)
    graph.add_edge("B", "G", length=200)

    # Additional parallel edge to verify minimum edge selection
    graph.add_edge("S", "A", length=300)

    return graph


@pytest.mark.parametrize("map_name, start, goal", [
    ("downtown", 33369331, 33302879),
    ("campus", 12727041930, 34174403)
])
def test_dijkstra_shortest_path(map_name, start, goal):
    graph = load_map(map_name)
    result = dijkstra(graph, start, goal, 0)

    assert result is not None
    assert result["path"][0] == start
    assert result["path"][-1] == goal

    # Compare against NetworkX's shortest-path distance
    expected_distance = nx.shortest_path_length(
        graph, start, goal, weight="length"
    )

    assert result["distance_m"] == pytest.approx(expected_distance)
    assert result["cost_s"] == pytest.approx(
        expected_distance / (30 / 3.6)
    )

    assert result["expanded"] > 0
    assert result["runtime_s"] >= 0


@pytest.mark.parametrize(
    "penalty, path, distance, cost, left_turns", [
        (0, ["S", "A", "G"], 200, 24, 1),
        (10, ["S", "A", "G"], 200, 34, 1),
        (30, ["S", "B", "G"], 400, 48, 0),
        (60, ["S", "B", "G"], 400, 48, 0)
    ]
)
def test_dijkstra_turn_penalties(
    penalty, path, distance, cost, left_turns
):
    graph = create_test_graph()
    result = dijkstra(graph, "S", "G", penalty)

    assert result is not None
    assert result["path"] == path
    assert result["distance_m"] == pytest.approx(distance)
    assert result["cost_s"] == pytest.approx(cost)
    assert result["left_turns"] == left_turns


def test_same_start_and_goal():
    graph = create_test_graph()
    result = dijkstra(graph, "S", "S", 30)

    assert result is not None
    assert result["path"] == ["S"]
    assert result["distance_m"] == 0
    assert result["cost_s"] == 0
    assert result["left_turns"] == 0
    assert result["expanded"] == 0


def test_unreachable_goal():
    graph = create_test_graph()

    assert dijkstra(graph, "G", "S", 30) is None
