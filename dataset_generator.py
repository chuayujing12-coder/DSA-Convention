"""Generate matching location and trail CSV datasets for the GUI."""

import csv
import random
from pathlib import Path

LOCATION_FIELDS = [
    "location_id", "name", "type", "elevation", "risk_level", "supplies"
]
TRAIL_FIELDS = [
    "source", "destination", "distance", "travel_time", "danger_score", "status"
]

LOCATION_TYPES = [
    "entrance", "registration", "exhibition", "artist_alley",
    "gaming_zone", "main_stage", "food_court", "workshop", "photo_area"
]
SUPPLY_OPTIONS = [
    "water", "food", "first_aid", "rope", "radio", "information", "charging"
]


def generate_dataset(count: int, output_folder="data/generated", seed: int = 42):
    """Create a reproducible pair of location/trail CSV files.

    The first count-1 trails form an always-open spanning tree, ensuring every
    generated location is reachable. Extra trails provide alternative routes.
    Returns (locations_csv_path, trails_csv_path).
    """
    if count not in (100, 1000, 10000):
        raise ValueError("Dataset size must be 100, 1000, or 10000.")

    rng = random.Random(seed)
    location_ids = [f"L{i:05d}" for i in range(1, count + 1)]

    locations = []
    for index, location_id in enumerate(location_ids, start=1):
        supplies = rng.sample(SUPPLY_OPTIONS, k=rng.randint(1, 3))
        locations.append({
            "location_id": location_id,
            "name": f"Convention Location {index:05d}",
            "type": rng.choice(LOCATION_TYPES),
            "elevation": rng.randint(0, 100),
            "risk_level": rng.randint(1, 5),
            "supplies": "|".join(supplies),
        })

    trails = []
    used_edges = set()

    def add_trail(source, destination, must_be_open=False):
        edge = tuple(sorted((source, destination)))
        if edge in used_edges:
            return
        used_edges.add(edge)

        distance = round(rng.uniform(0.1, 10.0), 2)
        travel_speed = rng.uniform(2.0, 5.0)
        trails.append({
            "source": source,
            "destination": destination,
            "distance": distance,
            "travel_time": round(distance / travel_speed * 60, 2),
            "danger_score": round(rng.uniform(1.0, 5.0), 2),
            "status": "open" if must_be_open else rng.choices(
                ["open", "closed"], weights=[90, 10]
            )[0],
        })

    # Build a connected backbone: each new location connects to an earlier one.
    for index in range(1, count):
        parent_index = rng.randrange(index)
        add_trail(location_ids[parent_index], location_ids[index], must_be_open=True)

    # Add extra unique connections to create route choices.
    target_trails = count * 2
    while len(trails) < target_trails:
        first, second = rng.sample(location_ids, 2)
        add_trail(first, second)

    output_path = Path(output_folder)
    output_path.mkdir(parents=True, exist_ok=True)
    location_file = output_path / f"locations_{count}.csv"
    trail_file = output_path / f"trails_{count}.csv"

    with location_file.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=LOCATION_FIELDS)
        writer.writeheader()
        writer.writerows(locations)

    with trail_file.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=TRAIL_FIELDS)
        writer.writeheader()
        writer.writerows(trails)

    return str(location_file), str(trail_file)
