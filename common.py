from typing import Callable

class PathNotFoundError(RuntimeError): pass
type EvalFunc[T,A] = Callable[[Node[T,A]], float]

class Problem[T, A]:

    def __init__(self,
        initial_state: T,
        is_goal: Callable[[T], bool],
        actions: Callable[[T], set[A]],
        action_cost: Callable[[T, A, T], float],
        result: Callable[[T, A], T],
    ):
        self.initial_state = initial_state
        self.is_goal = is_goal
        self.actions = actions
        self.action_cost = action_cost
        self.result = result


class Node[T, A]:

    @staticmethod
    def default_f(_: Node[T,A]) -> float:
        raise RuntimeError("Evaluation function was not specified")

    f: EvalFunc = default_f

    def __init__(self,
        state: T,
        parent: Node[T, A] | None = None,
        action: A | None = None,
        path_cost: float = 0, 
    ):
        self.state = state
        self.parent = parent # vertex
        self.action = action # edge
        self.path_cost = path_cost

    # function to compare the different nodes in the frontie using f
    def __lt__(self, other: Node[T, A]):
        return self.f(self) < self.f(other)


def build_path[T,A](node: Node[T,A]) -> list[T | A]:

    path: list[T | A] = [node.state]
    while node.action and node.parent:
        path.append(node.action)
        path.append(node.parent.state)
        node = node.parent
    path.reverse()
    return path
