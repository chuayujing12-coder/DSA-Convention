"""Assessed searching algorithms.

Do not use bisect or third-party searching functions.
"""


def linear_search(records: list[dict], key: str, target) -> list[dict]:
    """Return every record whose value at ``key`` equals ``target``."""

    results = []

    for record in records:
        if key not in record:
            raise ValueError(f"Missing key: {key}")

        if record[key] == target:
            results.append(record)

    return results

def binary_search(sorted_records: list[dict], key: str, target) -> list[dict]:
    """Return all exact matches using binary search."""

    low = 0
    high = len(sorted_records) - 1
    found = -1

    # Find one matching position
    while low <= high:
        middle = (low + high) // 2

        if key not in sorted_records[middle]:
            raise ValueError(f"Missing key: {key}")

        if sorted_records[middle][key] == target:
            found = middle
            break

        elif sorted_records[middle][key] < target:
            low = middle + 1

        else:
            high = middle - 1

    # Target not found
    if found == -1:
        return []

    # Expand left to collect duplicates
    first = found

    while first > 0 and sorted_records[first - 1][key] == target:
        first -= 1

    # Expand right to collect duplicates
    last = found

    while (
        last < len(sorted_records) - 1
        and sorted_records[last + 1][key] == target
    ):
        last += 1

    return sorted_records[first:last + 1]

