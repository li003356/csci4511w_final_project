import pytest

from src.map_loader import load_map
from src.dijkstra import dijkstra
from src.astar import astar


@pytest.mark.parametrize("map_name, start, goal", [
    ("downtown", 33369331, 33302879),
    ("campus", 12727041930, 34174403)
])
@pytest.mark.parametrize("penalty", [0, 10, 30, 60])
def test_astar(map_name, start, goal, penalty):
    graph = load_map(map_name)

    d = dijkstra(graph, start, goal, penalty)
    a_zero = astar(graph, start, goal, penalty, "zero")
    a_straight = astar(graph, start, goal, penalty, "straight_line")

    # Verify that all algorithms find a solution
    assert d is not None
    assert a_zero is not None
    assert a_straight is not None

    # Compare optimal costs
    assert a_zero["cost_s"] == pytest.approx(d["cost_s"])
    assert a_straight["cost_s"] == pytest.approx(d["cost_s"])

    # Compare Dijkstra and A* with zero heuristic
    assert a_zero["path"] == d["path"]
    assert a_zero["expanded"] == d["expanded"]

    # Verify route endpoints and cost calculations
    for result in [d, a_zero, a_straight]:
        assert result["path"][0] == start
        assert result["path"][-1] == goal

        expected_cost = (
            result["distance_m"] / (30 / 3.6)
            + penalty * result["left_turns"]
        )

        assert result["cost_s"] == pytest.approx(expected_cost)

        assert result["runtime_s"] >= 0


def test_invalid_heuristic():
    graph = load_map("downtown")

    with pytest.raises(ValueError):
        astar(graph, 33369331, 33302879, 0, "invalid")


def test_same_start_and_goal():
    graph = load_map("downtown")
    start = 33369331

    for heuristic in ["zero", "straight_line"]:
        result = astar(graph, start, start, 30, heuristic)

        assert result is not None
        assert result["path"] == [start]
        assert result["cost_s"] == 0
        assert result["distance_m"] == 0
        assert result["left_turns"] == 0
        assert result["expanded"] == 0
