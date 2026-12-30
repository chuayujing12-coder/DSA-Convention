# Six Degrees of Anything: Fandom Convention Quest

A graph-based adventure application that helps users explore a fandom convention, search and sort location records, and find routes between locations using different graph algorithms.

## Project at a Glance

- **Course:** BWS21103 Data Structures and Algorithms
- **Project:** Lost in the Wild
- **Theme:** Fandom Convention Quest
- **Team:** [Insert team members' names]
- **Status:** Tested course project

![Fandom Convention Quest Dashboard](screenshots/Dashboard.png)

## What the System Does

Fandom Convention Quest simulates a convention environment where users navigate between different locations connected by trails.

Users can explore location information, search for specific locations, sort location records, and find routes between destinations. The system also allows users to close or reopen trails to simulate changes in the available connections.

The application provides the following features:

1. **Dataset Management** – Load location and trail CSV files or generate new datasets containing 100, 1,000 or 10,000 locations.
2. **Explore Locations** – Display available location records and their information.
3. **Search and Sort** – Search location records using linear or binary search and organize records using insertion sort or merge sort.
4. **Route Finder** – Explore reachable locations and find routes using DFS, BFS and Dijkstra's algorithm.
5. **Trail Management** – Close or reopen trails and update the graph accordingly.
6. **Performance Analysis** – Measure and compare the execution time of sorting and searching algorithms.

## Algorithms in Action

| Algorithm | Purpose in Our Project |
|---|---|
| Insertion Sort | Sort location records using insertion sort. |
| Merge Sort | Sort location records efficiently using divide and conquer. |
| Linear Search | Find all exact matches by checking records sequentially. |
| Binary Search | Find all exact matches in records sorted by the selected key. |
| DFS | Explore locations reachable from a starting location. |
| BFS | Find a route with the fewest connections (edges). |
| Dijkstra | Find a minimum-cost route based on distance, travel time or danger score. |

### Data Structures Used

- **List:** Stores location records, trails and route results.
- **Dictionary:** Stores record attributes and graph connections.
- **Set:** Tracks visited locations.
- **Stack:** Supports DFS traversal.
- **Queue:** Supports BFS traversal.
- **Priority Queue:** Supports Dijkstra's algorithm.

The convention trail network is represented using an undirected weighted adjacency list. Each open trail stores distance, travel time and danger score. Closed trails are excluded from the active graph.

## How to Run

### Requirements

- Python 3
- Tkinter (normally included with standard Python installations)

The project uses Python standard-library modules and does not require additional third-party packages.

### Steps

1. Download or clone the project repository.
2. Extract the project ZIP file if necessary.
3. Open the project folder in your Python IDE or terminal.
4. Ensure that the `data` folder and the required CSV files are available.
5. Run the graphical application:

```bash
python main_gui.py
```

6. The Fandom Convention Quest application will open. Select a feature from the navigation menu.

**Important:** Run the application from the project folder containing `main_gui.py` so that the relative project data structure remains accessible.

## Dataset Generation

The project includes a dataset generator in `dataset_generator.py`.

The `generate_dataset()` function generates matching location and trail CSV files for three supported dataset sizes.

| Dataset size | Number of locations | Number of trails |
|---:|---:|---:|
| Small | 100 | 200 |
| Medium | 1,000 | 2,000 |
| Large | 10,000 | 20,000 |

The generator uses a fixed random seed by default to produce reproducible datasets.

The first set of trails creates an open connected backbone. Additional trails provide alternative connections and may be open or closed.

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

Users can generate and load a dataset through the Dataset Management page.

## Results and Evidence

The application includes performance measurements for comparing sorting and searching algorithms.

Execution time is measured using Python's `time.perf_counter()`.

The performance experiment compares:

- Insertion Sort and Merge Sort.
- Linear Search and Binary Search.
- Dataset sizes of 100, 1,000 and 10,000 records.

### Performance Findings

[Insert actual measured results, including the algorithm, dataset size and execution time with units.]

### Functional Testing

[Insert evidence of a route changing after a trail is closed or reopened.]

### Screenshots

- [Dashboard](screenshots/Dashboard.png)
- [Location Display](screenshots/Display.png)
- [Search and Sort](screenshots/Search&sort.png)
- [Route Finder](screenshots/Route_finder.png)
- [Trail Management](screenshots/Trail_management.png)
- [Performance Analysis](screenshots/performance_analysis.png)

## Individual Contributions

| Member | Contribution | Evidence |
|---|---|---|
| Member 1: [Name] | [Describe actual documentation and project responsibilities.] | [Insert evidence or file reference] |
| Member 2: [Name] | [Describe actual documentation and project responsibilities.] | [Insert evidence or file reference] |
| Member 3: [Name] | [Describe actual programming and testing responsibilities.] | [Insert evidence or file reference] |
| Member 4: [Name] | [Describe actual programming and integration responsibilities.] | [Insert evidence or file reference] |

## AI Use and Acknowledgements

AI assistance, including ChatGPT, was used during parts of the project for algorithm implementation guidance, debugging, graphical interface development and documentation preparation.

The team reviewed, modified and tested the suggested implementations. For example, an initial GUI layout caused overlapping components. The team identified the layout issue, reorganized the interface and tested the corrected version.

All team members remain responsible for understanding the integrated system, explaining the implemented algorithms and verifying the correctness of the final application.

Further details of project decisions and AI assistance are recorded in:

[Read the Expedition Log](expedition_log.md)

[Read the Design Document](design_document.md)

---

**BWS21103 Data Structures and Algorithms**  
**Six Degrees of Anything: Fandom Convention Quest**
