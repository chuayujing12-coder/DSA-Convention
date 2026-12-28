"""Graph traversal and pathfinding algorithms."""
from collections import deque


def dfs(graph: dict, start: str) -> list[str]:
    """Return vertices reachable from start in DFS visitation order."""

    # Step 1: Validate starting vertex
    if start not in graph:
        raise ValueError("Starting vertex does not exist")

    # Step 2: Initialise
    visited = set()
    stack = [start]
    order = []

    # Step 3: Explore graph
    while stack:

        # Remove the last item (LIFO)
        current = stack.pop()

        # Skip already visited vertices
        if current in visited:
            continue

        # Mark as visited
        visited.add(current)
        order.append(current)

        # Add unvisited neighbours
        for neighbour in reversed(list(graph[current])):
            if neighbour not in visited:
                stack.append(neighbour)

    # Step 4: Return visitation order
    return order



def bfs_shortest_path(graph: dict, start: str, destination: str) -> list[str]:
    """Return a path with the fewest edges using BFS."""

    # Step 1: Validate endpoints
    if start not in graph or destination not in graph:
        raise ValueError("Starting or destination vertex does not exist")

    # Step 2: Initialise queue and tracking structures
    queue = deque([start])
    visited = {start}
    parent = {}

    # Step 3: Explore graph
    while queue:
        current = queue.popleft()

        # Destination found
        if current == destination:
            break

        for neighbour in graph[current]:

            if neighbour not in visited:
                visited.add(neighbour)
                parent[neighbour] = current
                queue.append(neighbour)

    # Step 4: Check whether destination is reachable
    if destination not in visited:
        return []

    # Step 5: Reconstruct path backwards
    path = []
    current = destination

    while current != start:
        path.append(current)
        current = parent[current]

    path.append(start)

    # Reverse to get start -> destination
    path.reverse()

    return path



def dijkstra(
    graph: dict,
    start: str,
    destination: str,
    weight: str = "distance",
) -> tuple[list[str], float]:
    if start not in graph or destination not in graph:
        raise ValueError("Starting or destination vertex does not exist")

    if weight not in ["distance", "travel_time", "danger_score"]:
        raise ValueError("Unsupported weight")

    distances = {start: 0.0}
    parent = {}

    priority_queue = [(0.0, start)]

    while priority_queue:
        current_cost, current = heapq.heappop(priority_queue)

        if current_cost != distances[current]:
            continue

        if current == destination:
            break

        for neighbour, edge_data in graph[current].items():

            new_cost = current_cost + edge_data[weight]

            if new_cost < distances.get(neighbour, float("inf")):

                distances[neighbour] = new_cost
                parent[neighbour] = current

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbour)
                )

    if destination not in distances:
        return [], float("inf")

    path = []
    current = destination

    while current != start:
        path.append(current)
        current = parent[current]

    path.append(start)
    path.reverse()

    return path, distances[destination]


def path_cost(graph: dict, path: list[str], weight: str) -> float:

    if weight not in ["distance", "travel_time", "danger_score"]:
        raise ValueError("Unsupported weight")

    if len(path) <= 1:
        return 0.0

    total = 0.0

    for i in range(len(path) - 1):

        current = path[i]
        neighbour = path[i + 1]

        if neighbour not in graph[current]:
            raise ValueError("Path contains disconnected locations")

        total += graph[current][neighbour][weight]

    return total


from data_loader import load_locations, load_trails
from graph import build_graph
from pathfinding import bfs_shortest_path

locations = load_locations("data/locations.csv")
trails = load_trails("data/trails.csv")
graph = build_graph(locations, trails)

path = bfs_shortest_path(graph, "L01", "L05")

print("BFS path:", path)
print("Number of edges:", len(path) - 1)