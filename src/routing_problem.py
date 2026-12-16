
from aima.search import Problem
from .turn_penalties import is_left_turn


class RoadProblem(Problem):
    def __init__(self, graph, start, goal, left_penalty=0):
        super().__init__((None, start), goal)
        self.graph = graph
        self.left_penalty = left_penalty
        self.speed = 30 / 3.6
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

        length = min(
            float(edge["length"])
            for edge in self.graph[current][next_node].values()
        )

        new_cost = cost + length / self.speed

        if prev is not None:
            if is_left_turn(self.graph, prev, current, next_node):
                new_cost += self.left_penalty

        return new_cost
