
import time

from aima.search import uniform_cost_search
from .routing_problem import RoadProblem
from .turn_penalties import is_left_turn


def dijkstra(graph, start, goal, left_penalty=0):
    problem = RoadProblem(graph, start, goal, left_penalty)

    start_time = time.perf_counter()
    solution = uniform_cost_search(problem)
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
