import osmnx as ox

def zero_heuristic(node):
    '''
    zero heuristic
    h(n) = 0
    '''
    return 0

def straight_line_heuristic(problem, node):
    '''
    straight-line travel-time heuristic
    h(n) = distance(n, goal) / speed
    '''
    current = node.state[1]

    a = problem.graph.nodes[current]
    b = problem.graph.nodes[problem.goal]

    distance = ox.distance.great_circle(
        a["y"], a["x"], b["y"], b["x"]
    )

    return distance / problem.speed


def conservative_heuristic(problem, node):
    """
    Conservative straight-line heuristic.
    h(n) = 0.5 * distance / speed
    """
    return 0.5 * straight_line_heuristic(problem, node)


def weighted_heuristic(problem, node):
    """
    Weighted straight-line heuristic.
    h(n) = 1.5 * distance / speed
    """
    return 1.5 * straight_line_heuristic(problem, node)
