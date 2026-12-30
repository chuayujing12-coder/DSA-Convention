
"""Six Degrees of Anything: Fandom Convention Quest.

Application entry point integrating sorting, searching, graph traversal,
pathfinding, dynamic trail updates, and performance experiments.
"""

from pathlib import Path
import random
import time

from data_loader import load_locations, load_trails
from graph import build_graph, update_trail_status
from pathfinding import bfs_shortest_path, dfs, dijkstra, path_cost
from searching import binary_search, linear_search
from sorting import sort_records


# ---------------------------------------------------------
# DATA FILES
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

LOCATIONS_FILE = DATA_DIR / "convention_locations.csv"
TRAILS_FILE = DATA_DIR / "convention_trails.csv"



# ---------------------------------------------------------
# DISPLAY HELPERS
# ---------------------------------------------------------

def display_menu() -> None:
    print("\n" + "=" * 55)
    print("       SIX DEGREES OF ANYTHING")
    print("          FANDOM CONVENTION QUEST")
    print("=" * 55)
    print("1. Display locations and trails")
    print("2. Sort locations")
    print("3. Search locations")
    print("4. Explore reachable locations (DFS)")
    print("5. Find shortest route by segments (BFS)")
    print("6. Find optimal route (Dijkstra)")
    print("7. Close or reopen a trail")
    print("8. Run performance experiment")
    print("9. Exit")
    print("=" * 55)


def display_locations(locations: list[dict]) -> None:
    print("\n--- LOCATIONS ---")

    for location in locations:
        supplies = ", ".join(location["supplies"]) or "None"

        print(
            f'{location["location_id"]} | '
            f'{location["name"]} | '
            f'Type: {location["type"]} | '
            f'Elevation: {location["elevation"]} | '
            f'Risk: {location["risk_level"]} | '
            f'Supplies: {supplies}'
        )


def display_trails(trails: list[dict]) -> None:
    print("\n--- TRAILS ---")

    for trail in trails:
        print(
            f'{trail["source"]} -> {trail["destination"]} | '
            f'Distance: {trail["distance"]} | '
            f'Time: {trail["travel_time"]} | '
            f'Danger: {trail["danger_score"]} | '
            f'Status: {trail["status"]}'
        )


def display_route(path: list[str], locations: list[dict]) -> None:
    if not path:
        print("No route available.")
        return

    name_lookup = {
        location["location_id"]: location["name"]
        for location in locations
    }

    print("\nRoute:")
    print(" -> ".join(
        f"{location_id} ({name_lookup[location_id]})"
        for location_id in path
    ))


def get_location_id(prompt: str, graph: dict) -> str:
    location_id = input(prompt).strip().upper()

    if location_id not in graph:
        raise ValueError(f"Unknown location ID: {location_id}")

    return location_id


# ---------------------------------------------------------
# OPTION 2: SORTING
# ---------------------------------------------------------

def handle_sorting(locations: list[dict]) -> None:
    print("\nAvailable sorting keys:")
    print("1. Name")
    print("2. Elevation")
    print("3. Risk level")

    key_options = {
        "1": "name",
        "2": "elevation",
        "3": "risk_level"
    }

    choice = input("Select key: ").strip()

    if choice not in key_options:
        print("Invalid key selection.")
        return

    key = key_options[choice]

    algorithm = input(
        "Algorithm (insertion/merge): "
    ).strip().lower()

    if algorithm not in ["insertion", "merge"]:
        print("Invalid sorting algorithm.")
        return

    order = input("Order (ascending/descending): ").strip().lower()

    if order not in ["ascending", "descending"]:
        print("Invalid sorting order.")
        return

    descending = order == "descending"

    result = sort_records(
        locations,
        key,
        algorithm,
        descending
    )

    print(f"\nSorted by {key} using {algorithm} sort:")
    for record in result:
        print(record)


# ---------------------------------------------------------
# OPTION 3: SEARCHING
# ---------------------------------------------------------

def handle_searching(locations: list[dict]) -> None:
    print("\nAvailable search keys:")
    print("1. Location ID")
    print("2. Name")
    print("3. Type")
    print("4. Elevation")
    print("5. Risk level")

    key_options = {
        "1": "location_id",
        "2": "name",
        "3": "type",
        "4": "elevation",
        "5": "risk_level"
    }

    choice = input("Select search key: ").strip()

    if choice not in key_options:
        print("Invalid search key.")
        return

    key = key_options[choice]

    target_input = input("Enter search value: ").strip()

    if not locations:
        print("No locations available.")
        return

    if isinstance(locations[0][key], int):
        try:
            target = int(target_input)
        except ValueError:
            print("Please enter a valid integer.")
            return
    else:
        target = target_input

    algorithm = input(
        "Algorithm (linear/binary): "
    ).strip().lower()

    if algorithm == "linear":
        results = linear_search(locations, key, target)

    elif algorithm == "binary":
        # Binary search requires ascending order by the same key.
        sorted_locations = sort_records(
            locations,
            key,
            "merge",
            False
        )

        results = binary_search(
            sorted_locations,
            key,
            target
        )

    else:
        print("Invalid searching algorithm.")
        return

    print(f"\nNumber of matches: {len(results)}")

    for record in results:
        print(record)


# ---------------------------------------------------------
# OPTION 4: DEPTH-FIRST SEARCH
# ---------------------------------------------------------

def handle_dfs(graph: dict, locations: list[dict]) -> None:
    start = get_location_id(
        "Enter starting location ID: ",
        graph
    )

    result = dfs(graph, start)

    print("\nLocations reachable through DFS:")
    display_route(result, locations)

    print(f"Total reachable locations: {len(result)}")


# ---------------------------------------------------------
# OPTION 5: BREADTH-FIRST SEARCH
# ---------------------------------------------------------

def handle_bfs(graph: dict, locations: list[dict]) -> None:
    start = get_location_id(
        "Enter starting location ID: ",
        graph
    )

    destination = get_location_id(
        "Enter destination location ID: ",
        graph
    )

    path = bfs_shortest_path(
        graph,
        start,
        destination
    )

    display_route(path, locations)

    if path:
        print(f"Number of trail segments: {len(path) - 1}")


# ---------------------------------------------------------
# OPTION 6: DIJKSTRA
# ---------------------------------------------------------

def handle_dijkstra(graph: dict, locations: list[dict]) -> None:
    start = get_location_id(
        "Enter starting location ID: ",
        graph
    )

    destination = get_location_id(
        "Enter destination location ID: ",
        graph
    )

    print("\nOptimization criteria:")
    print("1. Distance")
    print("2. Travel time")
    print("3. Danger score")

    weight_options = {
        "1": "distance",
        "2": "travel_time",
        "3": "danger_score"
    }

    choice = input("Select criterion: ").strip()

    if choice not in weight_options:
        print("Invalid criterion.")
        return

    weight = weight_options[choice]

    path, total_cost = dijkstra(
        graph,
        start,
        destination,
        weight
    )

    display_route(path, locations)

    if path:
        print(f"Total {weight}: {total_cost:.2f}")


# ---------------------------------------------------------
# OPTION 7: DYNAMIC TRAIL DISRUPTION
# ---------------------------------------------------------

def handle_trail_update(
    locations: list[dict],
    trails: list[dict],
    graph: dict
) -> dict:

    print("\n--- UPDATE TRAIL STATUS ---")

    source = input("Enter first location ID: ").strip().upper()
    destination = input("Enter second location ID: ").strip().upper()

    if source not in graph or destination not in graph:
        print("Invalid location ID.")
        return graph

    print("1. Close trail")
    print("2. Reopen trail")

    choice = input("Select action: ").strip()

    if choice == "1":
        status = "closed"
    elif choice == "2":
        status = "open"
    else:
        print("Invalid action.")
        return graph

    # Save the previous graph to check whether a route changes.
    previous_graph = graph

    updated = update_trail_status(
        trails,
        source,
        destination,
        status
    )

    if not updated:
        print("Trail not found.")
        return graph

    # Rebuild graph to apply the updated trail status.
    graph = build_graph(locations, trails)

    print(f"\nTrail {source} - {destination} is now {status}.")

    start = input("Enter route starting location ID: ").strip().upper()
    destination_id = input("Enter route destination ID: ").strip().upper()

    if start not in graph or destination_id not in graph:
        print("Invalid route location ID.")
        return graph

    old_path, old_cost = dijkstra(
        previous_graph,
        start,
        destination_id,
        "distance"
    )

    new_path, new_cost = dijkstra(
        graph,
        start,
        destination_id,
        "distance"
    )

    print("\nPrevious route:")
    display_route(old_path, locations)

    print("\nUpdated route:")
    display_route(new_path, locations)

    if not new_path:
        print("The destination is no longer reachable.")
    elif old_path != new_path:
        print("The route has changed after the trail update.")
        print(f"New distance: {new_cost:.2f}")
    else:
        print("The previous route remains available.")
        print(f"Distance: {new_cost:.2f}")

    return graph


# ---------------------------------------------------------
# OPTION 8: PERFORMANCE EXPERIMENT
# ---------------------------------------------------------

class CountingDict(dict):
    """Dictionary that counts key-access operations."""

    def __init__(self, data: dict, counter: list[int]):
        super().__init__(data)
        self.counter = counter

    def __getitem__(self, key):
        self.counter[0] += 1
        return super().__getitem__(key)


def handle_performance() -> None:
    print("\n--- PERFORMANCE EXPERIMENT ---")
    print("Dataset sizes: 100, 1000, 10000")
    print("Using repeatable random data (seed = 42).")
    print("Operation measure: number of key accesses.")

    rng = random.Random(42)

    for size in [100, 1000, 10000]:

        records = [
            {
                "location_id": f"L{i:05d}",
                "risk_level": rng.randint(1, 5)
            }
            for i in range(size)
        ]

        insertion_counter = [0]
        merge_counter = [0]

        insertion_data = [
            CountingDict(record, insertion_counter)
            for record in records
        ]

        merge_data = [
            CountingDict(record, merge_counter)
            for record in records
        ]

        start = time.perf_counter()
        insertion_result = sort_records(
            insertion_data,
            "risk_level",
            "insertion"
        )
        insertion_time = time.perf_counter() - start

        start = time.perf_counter()
        merge_result = sort_records(
            merge_data,
            "risk_level",
            "merge"
        )
        merge_time = time.perf_counter() - start

        # Search for a value that exists in the dataset.
        target = 3

        linear_counter = [0]
        binary_counter = [0]

        linear_data = [
            CountingDict(record, linear_counter)
            for record in records
        ]

        binary_data = [
            CountingDict(record, binary_counter)
            for record in merge_result
        ]

        start = time.perf_counter()
        linear_result = linear_search(
            linear_data,
            "risk_level",
            target
        )
        linear_time = time.perf_counter() - start

        start = time.perf_counter()
        binary_result = binary_search(
            binary_data,
            "risk_level",
            target
        )
        binary_time = time.perf_counter() - start

        print(f"\nDataset size: {size}")
        print(
            f"Insertion sort: {insertion_time:.6f}s | "
            f"Key accesses: {insertion_counter[0]}"
        )
        print(
            f"Merge sort:     {merge_time:.6f}s | "
            f"Key accesses: {merge_counter[0]}"
        )
        print(
            f"Linear search:  {linear_time:.6f}s | "
            f"Key accesses: {linear_counter[0]}"
        )
        print(
            f"Binary search:  {binary_time:.6f}s | "
            f"Key accesses: {binary_counter[0]}"
        )

        # Verify that the algorithms return matching results.
        assert len(linear_result) == len(binary_result)


# ---------------------------------------------------------
# MAIN APPLICATION
# ---------------------------------------------------------

def main() -> None:
    try:
        locations = load_locations(str(LOCATIONS_FILE))
        trails = load_trails(str(TRAILS_FILE))
        graph = build_graph(locations, trails)

    except (FileNotFoundError, ValueError, KeyError) as error:
        print(f"Unable to load project data: {error}")
        return

    print("\nWelcome to Fandom Convention Quest!")
    print(f"Loaded {len(locations)} locations.")
    print(f"Loaded {len(trails)} trails.")

    while True:
        display_menu()

        choice = input("Enter your choice (1-9): ").strip()

        try:
            if choice == "1":
                display_locations(locations)
                display_trails(trails)

            elif choice == "2":
                handle_sorting(locations)

            elif choice == "3":
                handle_searching(locations)

            elif choice == "4":
                handle_dfs(graph, locations)

            elif choice == "5":
                handle_bfs(graph, locations)

            elif choice == "6":
                handle_dijkstra(graph, locations)

            elif choice == "7":
                graph = handle_trail_update(
                    locations,
                    trails,
                    graph
                )

            elif choice == "8":
                handle_performance()

            elif choice == "9":
                print("\nThank you for playing Fandom Convention Quest!")
                break

            else:
                print("Invalid choice. Please select 1-9.")

        except (ValueError, KeyError, IndexError) as error:
            print(f"Operation error: {error}")


if __name__ == "__main__":
    main()
