import pytest

from src.map_loader import load_map
from src.routing_problem import RoadProblem
from src.heuristics import (
    zero_heuristic,
    straight_line_heuristic,
    conservative_heuristic,
    weighted_heuristic
)
from aima.search import Node


@pytest.mark.parametrize("map_name, start, goal", [
    ("downtown", 33369331, 33302879),
    ("campus", 12727041930, 34174403)
])
def test_heuristic_values(map_name, start, goal):
    graph = load_map(map_name)
    problem = RoadProblem(graph, start, goal)

    start_node = Node(problem.initial)
    goal_node = Node((None, goal))

    # Zero heuristic
    assert zero_heuristic(start_node) == 0
    assert zero_heuristic(goal_node) == 0

    # Straight-line heuristic
    assert straight_line_heuristic(problem, start_node) >= 0
    assert straight_line_heuristic(problem, goal_node) == 0


    # Conservative heuristic
    assert conservative_heuristic(problem, start_node) == pytest.approx(
        0.5 * straight_line_heuristic(problem, start_node)
    )
    assert conservative_heuristic(problem, goal_node) == 0

    # Weighted heuristic
    assert weighted_heuristic(problem, start_node) == pytest.approx(
        1.5 * straight_line_heuristic(problem, start_node)
    )
    assert weighted_heuristic(problem, goal_node) == 0



@pytest.mark.parametrize("map_name", ["downtown", "campus"])
def test_straight_line_consistency(map_name):
    graph = load_map(map_name)

    for u in graph.nodes:
        for v in graph.successors(u):
            problem = RoadProblem(graph, u, v, left_penalty=0)

            state1 = problem.initial
            state2 = problem.result(state1, v)

            h = straight_line_heuristic(problem, Node(state1))
            cost = problem.path_cost(0, state1, v, state2)

            assert h >= 0
            assert cost >= 0

            # Road travel time must be at least straight-line travel time
            assert h <= cost + 1e-9, (
                f"{map_name}: edge {u} -> {v}, "
                f"heuristic={h}, cost={cost}"
            )
