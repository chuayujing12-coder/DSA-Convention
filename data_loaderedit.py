"""CSV loading and validation for Lost in the Wild."""

import csv


def load_locations(filename: str) -> list[dict]:
    """Load location records from CSV."""
    locations = []
    seen_ids = set()

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        
        required_fields = [
            "location_id", "name", "type",
            "elevation", "risk_level", "supplies"
        ]

        # Check whether required columns exist
        if not reader.fieldnames or any(
            field not in reader.fieldnames for field in required_fields
        ):
            raise ValueError("Missing required CSV column")

        for row in reader:

            # Check for missing values
            if any(not row[field] or not row[field].strip()
                   for field in required_fields):
                raise ValueError("Missing required field")

            location_id = row["location_id"].strip()

            # Check duplicate IDs
            if location_id in seen_ids:
                raise ValueError(f"Duplicate location_id: {location_id}")

            seen_ids.add(location_id)

            # Convert supplies into a list
            supplies_text = row["supplies"].strip()

            if supplies_text.lower() == "none":
                supplies = []
            else:
                supplies = supplies_text.split("|")

            # Create dictionary
            location = {
                "location_id": location_id,
                "name": row["name"].strip(),
                "type": row["type"].strip(),
                "elevation": int(row["elevation"]),
                "risk_level": int(row["risk_level"]),
                "supplies": supplies
            }

            locations.append(location)

    return locations


def load_trails(filename: str) -> list[dict]:
    """Load trail records from CSV."""
    trails = []

    required_fields = [
        "source", "destination", "distance",
        "travel_time", "danger_score", "status"
    ]

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        # Check required columns
        if not reader.fieldnames or any(
            field not in reader.fieldnames for field in required_fields
        ):
            raise ValueError("Missing required CSV column")

        for row in reader:

            # Check missing values
            if any(not row[field] or not row[field].strip()
                   for field in required_fields):
                raise ValueError("Missing required field")

            # Convert numerical values
            distance = float(row["distance"])
            travel_time = float(row["travel_time"])
            danger_score = float(row["danger_score"])

            # Check for negative weights
            if distance < 0 or travel_time < 0 or danger_score < 0:
                raise ValueError("Trail weights cannot be negative")

            # Convert status to lowercase
            status = row["status"].strip().lower()

            if status not in ["open", "closed"]:
                raise ValueError("Invalid trail status")

            trail = {
                "source": row["source"].strip(),
                "destination": row["destination"].strip(),
                "distance": distance,
                "travel_time": travel_time,
                "danger_score": danger_score,
                "status": status
            }

            trails.append(trail)

    return trails



if __name__ == "__main__":
    locations = load_locations("data/test3.csv")
    trails = load_trails("data/test2.csv")

    print("Total locations:", len(locations))
    print("Total trails:", len(trails))

    print("\nFirst location:")
    print(locations[0])

    print("\nFirst trail:")
    print(trails[0])

