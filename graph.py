"""Graph construction and trail-status operations."""



def build_graph(locations: list[dict], trails: list[dict]) -> dict:
    """Build an undirected adjacency-list graph from open trails only."""

    graph = {}

    # Step 1: Add every location as a vertex
    for location in locations:
        location_id = location["location_id"]
        graph[location_id] = {}

    # Step 2: Process every trail
    for trail in trails:
        source = trail["source"]
        destination = trail["destination"]

        # Step 3: Check whether both locations exist
        if source not in graph or destination not in graph:
            raise ValueError("Trail references an unknown location")

        # Step 4: Only add open trails
        if trail["status"] == "open":

            weights = {
                "distance": trail["distance"],
                "travel_time": trail["travel_time"],
                "danger_score": trail["danger_score"]
            }

            # Add connection in both directions
            graph[source][destination] = weights.copy()
            graph[destination][source] = weights.copy()

    return graph



def update_trail_status(
    trails: list[dict], source: str, destination: str, status: str
) -> bool:
    """Set an undirected trail to open or closed."""

    # Step 1: Normalize and validate status
    status = status.strip().lower()

    if status not in ["open", "closed"]:
        raise ValueError("Status must be open or closed")

    # Step 2: Search for the matching trail
    for trail in trails:

        # Check both directions because the trail is undirected
        if (
            trail["source"] == source
            and trail["destination"] == destination
        ) or (
            trail["source"] == destination
            and trail["destination"] == source
        ):

            # Step 3: Update the status
            trail["status"] = status

            return True

    # Step 4: Trail does not exist
    return False



from data_loader import load_locations, load_trails
from graph import build_graph, update_trail_status

locations = load_locations("data/locations.csv")
trails = load_trails("data/trails.csv")

# Open the previously closed trail
result = update_trail_status(trails, "L14", "L13", "open")

print("Update successful:", result)

# Rebuild graph to reflect the updated status
graph = build_graph(locations, trails)

print("L13 connections:", graph["L13"])
print("L14 connections:", graph["L14"])

