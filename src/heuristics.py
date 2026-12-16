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
