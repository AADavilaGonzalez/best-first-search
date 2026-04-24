from collections.abc import Iterator
import heapq

from common import EvalFunc, PathNotFoundError, Problem, Node

def best_first_search[T,A](problem: Problem[T,A], f: EvalFunc[T,A]) -> Node[T,A]:

    class WeightedNode(Node): pass
    WeightedNode.f = staticmethod(f)
    # Making the generated class debug friendly
    WeightedNode.__name__ =  f"WeightedNode_{f.__name__}"

    def expand(problem: Problem[T,A], node: WeightedNode) -> Iterator[WeightedNode]:
        s = node.state
        for action in problem.actions(s):
            next_s = problem.result(s, action)
            cost = node.path_cost + problem.action_cost(s, action, next_s)
            yield WeightedNode(next_s, node, action, cost)

    node = WeightedNode(problem.initial_state)
    frontier = [node]
    reached = {node.state : node}

    while frontier:
        node = heapq.heappop(frontier)
        if problem.is_goal(node.state):
            return node
        for child in expand(problem, node):
            s = child.state
            # A new node or a better path was found
            if s not in reached or child.path_cost < reached[s].path_cost:
                reached[s] = child
                heapq.heappush(frontier, child)
    raise PathNotFoundError()
