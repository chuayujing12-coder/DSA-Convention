# Fandom Convention Quest

**Course:** BWS21103 – Data Structures and Algorithms  
**Project:** Lost in the Wild  
**Application theme:** Six Degrees of Anything – Fandom Convention Quest

## 1. Project Overview

Fandom Convention Quest is a Python application that models a convention venue as a network of locations connected by trails. It helps users explore locations, organize and search location records, find routes, and manage trail availability.

The venue is represented as an **undirected weighted graph**:

- Each location is a vertex.
- Each open trail is an edge between two locations.
- Each trail stores distance, travel time, and danger score as its weights.
- Closed trails are excluded from the active graph.
- Locations remain in the graph even if they have no open connecting trails.

The project demonstrates sorting, searching, graph traversal, shortest-path algorithms, CSV data handling, and algorithm performance measurement.

## 2. Main Features

### Dashboard

Displays the current number of locations, trails, and open trails.

### Dataset Management

Users can:

- Load a pair of existing location and trail CSV files.
- Generate and load a matching dataset with **100, 1,000, or 10,000 locations**.
- Generate both location and trail CSV files together.

Generated datasets are saved in `data/generated/`. The generator uses a fixed random seed (`42`) by default to make the generated data reproducible. It creates twice as many trails as locations. The first `n - 1` trails form an open connected backbone; additional trails create alternative connections and may be open or closed.

### Explore Locations

Displays the available location records.

### Search & Sort

Users can choose a field and algorithm to organize or search location records.

**Sorting algorithms**

- Insertion Sort
- Merge Sort
- Ascending or descending order

**Searching algorithms**

- Linear Search
- Binary Search

The application displays the dataset size and measured execution time for each operation. Binary Search uses an ascending-sorted copy of the data; the preparation sort is performed before the search timer starts, so the displayed time measures the search operation rather than the sorting preparation.

### Route Finder

Users can select a starting location, destination, and route algorithm:

- **DFS (Depth-First Search):** explores reachable locations using a stack.
- **BFS (Breadth-First Search):** finds a route with the fewest edges in an unweighted graph.
- **Dijkstra's Algorithm:** finds a minimum-cost route using distance, travel time, or danger score.

### Trail Management

Users can close or reopen a trail. After a trail status is changed, the graph is rebuilt so route-finding operations use the updated network.

### Performance Analysis

The application includes a performance comparison page for sorting and searching algorithms across different dataset sizes. The Search & Sort page also measures execution time when an operation is run.

## 3. Algorithms and Time Complexity

| Algorithm | Purpose | Time complexity |
|---|---|---|
| Insertion Sort | Sort location records | Best: `O(n)`; average/worst: `O(n²)` |
| Merge Sort | Sort location records | `O(n log n)` |
| Linear Search | Find all exact matches | `O(n)` |
| Binary Search | Find exact matches in sorted data | `O(log n)` search; duplicate collection may add work for matching records |
| DFS | Explore reachable vertices | `O(V + E)` |
| BFS | Find a fewest-edge route | `O(V + E)` |
| Dijkstra | Find a minimum-weight route | `O((V + E) log V)` with an adjacency list and heap-based priority queue |

`n` is the number of location records, `V` is the number of graph vertices, and `E` is the number of open graph edges.

## 4. Project Structure

```text
Student_Package/
├── main_gui.py                 # Tkinter graphical application (main entry point)
├── main.py                     # Console application
├── dataset_generator.py        # Generates matching location and trail datasets
├── data_loaderedit.py          # Loads and validates CSV data for the GUI
├── graphedit.py                # Builds the graph and updates trail status
├── sorting.py                  # Insertion Sort and Merge Sort
├── searching.py                # Linear Search and Binary Search
├── pathfindingedit.py          # DFS, BFS, and Dijkstra for the GUI
├── data/
│   ├── convention_locations.csv
│   ├── convention_trails.csv
│   └── generated/              # Generated datasets are saved here
├── screenshots/                # Application screenshots
├── design_document.md          # Design and implementation details
└── README.md
```

The package also contains supporting or earlier versions of some modules. The GUI uses the `*edit.py` data-loading, graph, and pathfinding modules listed above, together with `sorting.py`, `searching.py`, and `dataset_generator.py`.

## 5. Requirements

- Python 3.10 or later is recommended.
- Tkinter and the Python standard library.
- No third-party Python packages are required for the main application.

Tkinter is included with many standard Python installations. On some Linux distributions, it may need to be installed separately through the operating system's package manager.

## 6. How to Run

1. Extract the project package.
2. Open a terminal or command prompt.
3. Change directory to the `Student_Package` folder (the folder containing `main_gui.py`).
4. Run:

```bash
python main_gui.py
```

If your system uses the `python3` command, run:

```bash
python3 main_gui.py
```

The application loads the default files `data/convention_locations.csv` and `data/convention_trails.csv` when it starts.

## 7. Generating a Dataset

1. Open **Dataset Management** from the navigation panel.
2. Select `100`, `1000`, or `10000` from the dataset-size list.
3. Click **Generate & Load**.
4. The application generates both CSV files in `data/generated/`, validates them, builds the graph, and loads the new dataset into the application.
5. Check the Dashboard to see the updated location, trail, and open-trail counts.

The generated filenames follow this pattern:

```text
data/generated/locations_100.csv
data/generated/trails_100.csv
```

The number in the filenames changes according to the selected dataset size.

The generator can also be called from Python:

```python
from dataset_generator import generate_dataset

locations_file, trails_file = generate_dataset(100, seed=42)
print(locations_file)
print(trails_file)
```

The accepted sizes are `100`, `1000`, and `10000`.

## 8. CSV Data Format

### Location CSV

The location file must contain these columns:

| Column | Description | Expected value |
|---|---|---|
| `location_id` | Unique location identifier | Text |
| `name` | Location name | Text |
| `type` | Location category | Text |
| `elevation` | Location elevation value | Integer |
| `risk_level` | Risk level | Integer |
| `supplies` | Available supplies separated by `\|` | Text; use `none` if empty |

### Trail CSV

The trail file must contain these columns:

| Column | Description | Expected value |
|---|---|---|
| `source` | Starting location ID | Must match a location ID |
| `destination` | Connected location ID | Must match a location ID |
| `distance` | Trail distance | Non-negative number |
| `travel_time` | Estimated travel time | Non-negative number |
| `danger_score` | Trail danger score | Non-negative number |
| `status` | Trail availability | `open` or `closed` |

When loading a dataset, select both CSV files. The location and trail files should belong to the same dataset, and every trail endpoint should refer to a location in the location file.

## 9. Performance Measurement Notes

Execution time is measured with Python's `time.perf_counter()`, which is suitable for measuring short elapsed-time intervals. Results can vary between runs because of hardware, background processes, Python runtime conditions, and dataset characteristics.

For a fair comparison:

- Use the same dataset when comparing algorithms.
- Keep the search field and target value consistent when comparing search methods.
- Binary Search must receive data sorted by the same key in ascending order.
- Consider running an experiment more than once and comparing the results rather than relying on one very short timing measurement.

## 10. Screenshots

Application screenshots are available in the `screenshots/` folder, including the dashboard, route finder, trail management, and Search & Sort pages.

## 11. Learning Outcomes

Through this project, the application demonstrates how data structures and algorithms can be applied to a practical location-network problem. It combines record processing with graph-based route exploration and shows how algorithm choices affect performance as dataset size increases.
