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

| Dataset Size | Number of Locations | Number of Trails |
|---|---:|---:|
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

The application was tested using three dataset sizes: 100, 1,000 and 10,000 records. Execution time was measured using Python's `time.perf_counter()`.

**Sorting Performance**

| Dataset Size | Insertion Sort (seconds) | Merge Sort (seconds) |
|---:|---:|---:|
| 100 | 0.000833 | 0.000281 |
| 1,000 | 0.050221 | 0.003403 |
| 10,000 | 5.202157 | 0.040788 |

**Searching Performance**

| Dataset Size | Linear Search (seconds) | Binary Search (seconds) |
|---:|---:|---:|
| 100 | 0.000027 | 0.000010 |
| 1,000 | 0.000159 | 0.000036 |
| 10,000 | 0.001287 | 0.000240 |

**Analysis:**

- Merge Sort performed better than Insertion Sort as the dataset size increased. For 10,000 records, Merge Sort took approximately 0.041 seconds, while Insertion Sort took approximately 5.202 seconds.
- Binary Search was faster than Linear Search in all three recorded experiments.
- Binary Search requires the records to be sorted according to the selected search key before searching.
- The results demonstrate that algorithm efficiency becomes increasingly important when processing larger datasets.

Execution times may vary depending on hardware specifications and background processes.

### Functional Testing

Functional testing was conducted to verify the main features of the Fandom Convention Quest application.

The following tests demonstrate the expected behaviour of the system:

| Test | Functionality | Expected Result | Actual Result |
|---|---|---|---|
| 1 | Load location and trail CSV files | Location and trail records are loaded successfully. | Both datasets were loaded successfully. |
| 2 | Generate a dataset | The system generates matching location and trail CSV files for the selected dataset size. | Datasets of 100, 1,000 and 10,000 locations were generated successfully. |
| 3 | Sorting | Location records are displayed in the selected sorting order. | Insertion Sort and Merge Sort sorted the records correctly. |
| 4 | Searching | Matching location records are returned. | Linear Search and Binary Search returned the expected matching records. |
| 5 | DFS | Reachable locations are explored from the starting location. | Reachable locations were displayed correctly. |
| 6 | BFS | A route with the fewest connections is returned. | The route with the fewest edges was returned correctly. |
| 7 | Dijkstra | A minimum-cost route is calculated using the selected weight. | The route and total cost were displayed correctly. |
| 8 | Close a trail | The selected trail is removed from the active graph. | The trail was successfully closed and excluded from route calculations. |
| 9 | Reopen a trail | The selected trail is restored to the active graph. | The trail was successfully reopened and restored to route calculations. |
| 10 | Graph Visualization | Locations and open trail connections are displayed. | The graph and location details were displayed correctly. |

**Trail Management Testing**

Trail management was tested by changing a trail's status between open and closed.

When a trail was closed, the connection was removed from the active graph. Consequently, route calculations could no longer use that connection. When the trail was reopened, the connection became available again.

This confirms that changes in trail status affect the graph and its route calculations.

**Edge Case Testing**

The application was also tested with several special conditions:

- Searching for a nonexistent location returned no matching records.
- Searching an empty dataset returned an empty result without errors.
- Selecting the same starting and destination location returned a zero-cost route in Dijkstra's algorithm.
- Attempting to find a route between disconnected locations correctly reported that no route was available.
- Performing DFS from an isolated location returned only the starting location.

Overall, the functional tests confirmed that the main application features operated as expected under the tested conditions.

### Screenshots

- [Dashboard](screenshots/Dashboard.png)
- [Location Display](screenshots/Display.png)
- [Search and Sort](screenshots/Search&Sort.png)
- [Route Finder](screenshots/RouteFinder.png)
- [Trail Management](screenshots/Trail_Management.png)
- [Performance Analysis](screenshots/Analysis.png)

## Individual Contributions

| Member | Contribution | Evidence |
|---|---|---|
| Member 1: [AHMAD HAFIZULAZMI BIN HASHIM] |Implemented data loading and dataset generation. Responsible for preparing location and trail data and supporting different dataset sizes. | `data_loader.py`, `dataset_generator.py`; [Data Loader](screenshots/Data_loader.png), [Dataset Generator](screenshots/dataset_generator.png), [Dataset Management](screenshots/Dataset_Management.png). |
| Member 2: [MUHAMMAD HAKIMI BIN ZULFAHMI] | Implemented and tested sorting and searching algorithms. |`sorting.py`, `searching.py`; [Sorting](screenshots/sorting.png), [Searching](screenshots/searching.png), [Search and Sort](screenshots/Search&Sort.png), [Performance Analysis](screenshots/Analysis.png). |
| Member 3: [MUHAMMAD ANIQ ILYAS BIN MOHAMMED YUSSOP] | Designed the undirected weighted adjacency-list graph and implemented graph traversal and pathfinding algorithms, including DFS, BFS and Dijkstra's algorithm. | `graph.py`, `pathfinding.py`; [Graph Visualization](screenshots/graph.png), [Pathfinding](screenshots/pathfinding.png), [Route Finder](screenshots/RouteFinder.png). |
| Member 4: [CHUA YU JING] | Developed the Tkinter graphical user interface and integrated the application features, including route finding, trail management, dataset management and performance analysis. | `main_gui.py`, `main.py`; [Main GUI](screenshots/main_gui.png), [Dashboard](screenshots/Dashboard.png), [Trail Management](screenshots/Trail_Management.png), [Route Finder](screenshots/RouteFinder.png). |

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
