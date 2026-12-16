import time

from aima.search import astar_search
from .routing_problem import *
from .turn_penalties import *
from .heuristics import *


def astar(graph, start, goal, left_penalty=0, heuristic="straight_line"):
    problem = RoadProblem(graph, start, goal, left_penalty)

    if heuristic == "zero":
        h = zero_heuristic
    elif heuristic == "straight_line":
        def h(node):
            return straight_line_heuristic(problem, node)
    
    elif heuristic == "conservative":
        def h(node):
            return conservative_heuristic(problem, node)

    elif heuristic == "weighted":
        def h(node):
            return weighted_heuristic(problem, node)

    else:
        raise ValueError(f"Unknown heuristic: {heuristic}")

    start_time = time.perf_counter()
    solution = astar_search(problem, h=h)
    runtime = time.perf_counter() - start_time

    if solution is None:
        return None

    path = [node.state[1] for node in solution.path()]

    distance = sum(
        min(float(e["length"]) for e in graph[u][v].values())
        for u, v in zip(path, path[1:])
    )

    left_turns = sum(
        is_left_turn(graph, path[i-1], path[i], path[i+1])
        for i in range(1, len(path)-1)
    )

    return {
        "path": path,
        "distance_m": distance,
        "cost_s": solution.path_cost,
        "left_turns": left_turns,
        "expanded": problem.expanded,
        "runtime_s": runtime
    }
