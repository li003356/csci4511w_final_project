
import csv
import random
import osmnx as ox
from dijkstra import dijkstra

random.seed(42)
results = []

for map_name in ["downtown", "campus"]:
    graph = ox.load_graphml(f"{map_name}.graphml")
    nodes = list(graph.nodes)

    for pair_id in range(20):
        start, goal = random.sample(nodes, 2)

        for penalty in [0, 10, 30, 60]:
            result = dijkstra(graph, start, goal, penalty)

            if result is None:
                continue

            results.append({
                "map": map_name,
                "pair": pair_id,
                "start": start,
                "goal": goal,
                "penalty_s": penalty,
                "distance_m": result["distance_m"],
                "cost_s": result["cost_s"],
                "left_turns": result["left_turns"],
                "expanded": result["expanded"],
                "runtime_s": result["runtime_s"]
            })

with open("dijkstra_results.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("Results saved:", len(results))
