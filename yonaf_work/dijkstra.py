
import sys
import math
import time
from pathlib import Path

import osmnx as ox
import networkx as nx

sys.path.insert(0, str(Path(__file__).parent / "aima-python"))
from aima.search import Problem, uniform_cost_search


def is_left_turn(graph, prev, current, next_node):
    """Estimate a left turn from intersection coordinates."""
    a = graph.nodes[prev]
    b = graph.nodes[current]
    c = graph.nodes[next_node]

    scale = math.cos(math.radians(float(b["y"])))

    x1 = (float(b["x"]) - float(a["x"])) * scale
    y1 = float(b["y"]) - float(a["y"])
    x2 = (float(c["x"]) - float(b["x"])) * scale
    y2 = float(c["y"]) - float(b["y"])

    angle = math.degrees(math.atan2(
        x1 * y2 - y1 * x2,
        x1 * x2 + y1 * y2
    ))

    return 30 <= angle < 150


class RoadProblem(Problem):
    def __init__(self, graph, start, goal, left_penalty=0):
        super().__init__((None, start), goal)
        self.graph = graph
        self.left_penalty = left_penalty
        self.speed = 30 / 3.6  # Assumed speed: meters/second
        self.expanded = 0

    def actions(self, state):
        self.expanded += 1
        return list(self.graph.successors(state[1]))

    def result(self, state, action):
        return (state[1], action)

    def goal_test(self, state):
        return state[1] == self.goal

    def path_cost(self, cost, state1, action, state2):
        prev, current = state1
        next_node = state2[1]

        # Shortest parallel road segment
        length = min(
            float(edge["length"])
            for edge in self.graph[current][next_node].values()
        )

        new_cost = cost + length / self.speed

        if prev is not None:
            if is_left_turn(self.graph, prev, current, next_node):
                new_cost += self.left_penalty

        return new_cost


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


if __name__ == "__main__":
    for map_name in ["downtown", "campus"]:
        graph = ox.load_graphml(f"{map_name}.graphml")
        nodes = list(graph.nodes)

        start = nodes[0]
        goal = nodes[100]

        print(f"\n{map_name.upper()}")

        for penalty in [0, 10, 30, 60]:
            result = dijkstra(graph, start, goal, penalty)

            if result is None:
                print("No route found")
                continue

            print(f"\nLeft-turn penalty: {penalty} seconds")
            print("Distance:", round(result["distance_m"], 2), "m")
            print("Travel cost:", round(result["cost_s"], 2), "s")
            print("Left turns:", result["left_turns"])
            print("Expanded states:", result["expanded"])
            print("Runtime:", round(result["runtime_s"], 5), "s")

            if penalty == 0:
                expected = nx.shortest_path_length(
                    graph, start, goal, weight="length"
                )
                print("Matches NetworkX:", math.isclose(
                    result["distance_m"], expected, abs_tol=0.001
                ))
