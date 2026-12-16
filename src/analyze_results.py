from pathlib import Path
import pandas as pd

results_path = Path(__file__).resolve().parent.parent / "results" / "dijkstra_results.csv"
df = pd.read_csv(results_path)

summary = df.groupby(["map", "penalty_s"]).agg(
    avg_distance=("distance_m", "mean"),
    avg_left_turns=("left_turns", "mean"),
    avg_cost=("cost_s", "mean"),
    avg_expanded=("expanded", "mean"),
    avg_runtime=("runtime_s", "mean")
)

print(summary.round(2).to_string())


import matplotlib.pyplot as plt

for map_name in ["campus", "downtown"]:
    data = summary.loc[map_name]

    plt.plot(
        data.index,
        data["avg_left_turns"],
        marker="o",
        label=map_name.capitalize()
    )

plt.xlabel("Left-turn penalty (seconds)")
plt.ylabel("Average number of left turns")
plt.title("Effect of Left-Turn Penalties on Route Selection")
plt.legend()
plt.grid(True)

plt.savefig(
    Path(__file__).resolve().parent.parent / "results" / "figures" / "left_turns_chart.png",
    dpi=300, bbox_inches="tight"
)
plt.show()



plt.figure()

for map_name in ["campus", "downtown"]:
    data = summary.loc[map_name]

    plt.plot(
        data.index,
        data["avg_distance"],
        marker="o",
        label=map_name.capitalize()
    )

plt.xlabel("Left-turn penalty (seconds)")
plt.ylabel("Average route distance (meters)")
plt.title("Effect of Left-Turn Penalties on Route Distance")
plt.legend()
plt.grid(True)

plt.savefig(
    Path(__file__).resolve().parent.parent / "results" / "figures" / "distance_chart.png",
    dpi=300, bbox_inches="tight"
)
plt.show()

