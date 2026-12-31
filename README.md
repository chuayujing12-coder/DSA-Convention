# Six Degrees of Anything: Fandom Convention Quest

A graph-based adventure application that simulates navigation within a fandom convention. Users can explore locations, search and sort records, visualize the convention network, and find routes using graph algorithms.

## Project Overview

- **Course:** BWS21103 Data Structures and Algorithms
- **Project:** Lost in the Wild
- **Theme:** Fandom Convention Quest
- **Programming Language:** Python
- **GUI Framework:** Tkinter

![Fandom Convention Quest Dashboard](screenshots/Dashboard (2).png)

## Features

| Feature | Description |
|---|---|
| Dashboard | Displays application information and current dataset statistics. |
| Explore Locations | Displays location records and their attributes. |
| Search & Sort | Searches location records and sorts them using different algorithms. |
| Route Finder | Uses DFS, BFS and Dijkstra to explore or calculate routes. |
| Trail Management | Closes or reopens trails and updates the active graph. |
| Graph Visualization | Displays the convention network and allows users to select locations to view their connections. |
| Performance Analysis | Compares sorting and searching performance using execution time and key accesses. |
| Dataset Management | Loads external CSV datasets or generates datasets containing 100, 1,000 or 10,000 locations. |

## Algorithms Implemented

| Algorithm | Purpose |
|---|---|
| Insertion Sort | Sorts location records using insertion sort. |
| Merge Sort | Sorts location records using divide and conquer. |
| Linear Search | Searches records sequentially for matching values. |
| Binary Search | Searches sorted records for matching values. |
| Depth-First Search (DFS) | Explores reachable locations using a stack. |
| Breadth-First Search (BFS) | Finds a route with the fewest edges using a queue. |
| Dijkstra's Algorithm | Finds a minimum-cost route based on distance, travel time or danger score. |

### Data Structures

- **List:** Stores location records, trails and route results.
- **Dictionary:** Stores location attributes and graph connections.
- **Set:** Tracks visited locations.
- **Stack:** Supports DFS traversal.
- **Queue:** Supports BFS traversal.
- **Priority Queue:** Supports Dijkstra's algorithm.

The convention network is represented using an **undirected weighted adjacency list**. Every location is retained as a vertex, including isolated locations. Open trails are represented as connections between locations, while closed trails are excluded from the active graph.

Each trail contains three weights:
- Distance
- Travel time
- Danger score

## Graph Visualization

The Graph Visualization page provides an overview of the convention network.

- Displays locations as graph nodes.
- Displays open trails as connections between nodes.
- Allows users to click a location to view its details and connected locations.
- Uses a force-directed layout for smaller datasets.
- Uses a grid-based layout for larger datasets to reduce layout calculation costs.

The Route Finder also displays the network and highlights the calculated BFS or Dijkstra route.

## Dataset Management

The application supports two ways to load data:

1. **Load CSV files:** Select a location CSV file and a trail CSV file.
2. **Generate a dataset:** Generate and automatically load a matching location and trail dataset.

Supported generated dataset sizes:

| Dataset | Locations | Trails |
|---|---:|---:|
| Small | 100 | 200 |
| Medium | 1,000 | 2,000 |
| Large | 10,000 | 20,000 |

The dataset generator uses a fixed random seed (`42`) by default to support reproducible experiments. It creates an open connected backbone and adds extra connections to provide alternative routes.

Generated files are saved in:

```text
data/generated/
```

Example filenames:

```text
locations_100.csv
trails_100.csv
locations_1000.csv
trails_1000.csv
locations_10000.csv
trails_10000.csv
```

## Project Structure

```text
DSAA/
│
├── data/
│   ├── convention_locations.csv
│   ├── convention_trails.csv
│   └── generated/
│
├── screenshots/
│
├── data_loader.py
├── dataset_generator.py
├── sorting.py
├── searching.py
├── graph.py
├── pathfinding.py
├── main.py
├── main_gui.py
│
├── README.md
├── design_document.md
├── testing.md
└── expedition_log.md
```

## How to Run

### Requirements

- Python 3
- Tkinter (normally included with standard Python installations)

The application uses Python standard-library modules and does not require additional third-party packages.

### Installation and Execution

1. Clone or download this repository.
2. Open the project folder in a Python IDE or terminal.
3. Ensure the `data` folder contains the required CSV files.
4. Run the graphical application:

```bash
python main_gui.py
```

To run the console version:

```bash
python main.py
```

Run the commands from the project folder so that the relative data paths are available.

## Performance Analysis

The application includes performance comparisons for:

- Insertion Sort and Merge Sort.
- Linear Search and Binary Search.
- Dataset sizes of 100, 1,000 and 10,000 records.

Execution time is measured using Python's `time.perf_counter()`. The performance page also displays recorded key accesses.

### Recorded Sorting Results

| Dataset Size | Insertion Sort (s) | Merge Sort (s) |
|---:|---:|---:|
| 100 | 0.000833 | 0.000281 |
| 1,000 | 0.050221 | 0.003403 |
| 10,000 | 5.202157 | 0.040788 |

### Recorded Searching Results

| Dataset Size | Linear Search (s) | Binary Search (s) |
|---:|---:|---:|
| 100 | 0.000027 | 0.000010 |
| 1,000 | 0.000159 | 0.000036 |
| 10,000 | 0.001287 | 0.000240 |

### Performance Findings

- Merge Sort performed better than Insertion Sort as dataset size increased.
- Binary Search required fewer key accesses than Linear Search in the recorded experiments.
- Binary Search requires the records to be sorted by the selected search key before searching.

Execution times may vary depending on hardware and background processes.

## Testing

Testing covers:

- CSV loading and data validation.
- Sorting and searching algorithms.
- DFS, BFS and Dijkstra route calculations.
- Trail closing and reopening.
- Graph visualization and route highlighting.
- GUI navigation and functionality.
- Edge cases such as empty searches, isolated locations and unreachable destinations.
- Performance comparisons using different dataset sizes.

Refer to [Testing Document](testing.md) for the detailed test cases and recorded results.

## Project Documentation

- [Design Document](design_document.md)
- [Testing Document](testing.md)
- [Expedition Log](expedition_log.md)

## AI Use and Acknowledgements

AI assistance, including ChatGPT, was used during parts of the project for implementation guidance, debugging, GUI development and documentation preparation.

The team reviewed, modified and tested the suggested implementations. Team members remain responsible for understanding the integrated system, explaining the algorithms and verifying the correctness of the final application.

---

**BWS21103 Data Structures and Algorithms**  
**Six Degrees of Anything: Fandom Convention Quest**
