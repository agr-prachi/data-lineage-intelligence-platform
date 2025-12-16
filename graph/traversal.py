import networkx as nx


def get_upstream_nodes(
        G: nx.DiGraph,
        start_node: str,
        max_depth: int = 3
) -> set[str]:
    """
    Returns all upstream nodes up to max_depth.
    """
    visited = set()
    frontier = {(start_node, 0)}

    while frontier:
        current, depth = frontier.pop()
        if depth >= max_depth:
            continue

        for parent in G.predecessors(current):
            if parent not in visited:
                visited.add(parent)
                frontier.add((parent, depth + 1))

    return visited


def get_downstream_nodes(
        G: nx.DiGraph,
        start_node: str,
        max_depth: int = 3
) -> set[str]:
    """
    Returns all downstream nodes up to max_depth.
    """
    visited = set()
    frontier = {(start_node, 0)}

    while frontier:
        current, depth = frontier.pop()
        if depth >= max_depth:
            continue

        for child in G.successors(current):
            if child not in visited:
                visited.add(child)
                frontier.add((child, depth + 1))

    return visited
