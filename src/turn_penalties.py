
import math


def is_left_turn(graph, prev, current, next_node):
    """Estimate a left turn using intersection coordinates."""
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
