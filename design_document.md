# Design Document: Six Degrees of Anything – Fandom Convention Quest

**Course:** BWS21103 Data Structures and Algorithms  
**Project:** Lost in the Wild – Fandom Convention Quest Theme

## Team

- Member 1: [AHMAD HAFIZULAZMI BIN HASHIM]
- Member 2: [MUHAMMAD HAKIMI BIN ZULFAHMI]
- Member 3: [MUHAMMAD ANIQ ILYAS BIN MOHAMMED YUSSOP]
- Member 4: [CHUA YU JING]

## 1. Module Responsibilities

The application is divided into several Python modules. Each module has a specific responsibility to make the system easier to maintain, test and understand.

| Module | Responsibility |
|---|---|
| `main_gui.py` | Provides a graphical user interface using Tkinter. |
| `main.py` | Runs the console application and displays the main menu. |
| `data_loader.py` | Loads location and trail information from CSV files and validates the data. |
| `sorting.py` | Implements insertion sort and merge sort for sorting location records. |
| `searching.py` | Implements linear search and binary search for finding location records. |
| `graph.py` | Constructs the graph using an adjacency list and manages trail status updates. |
| `pathfinding.py` | Implements DFS, BFS, Dijkstra and path-cost calculation. |


The data is first loaded from the CSV files through `data_loader.py`. The location and trail records are then passed to `graph.py` to construct the graph.

The sorting and searching modules process location records independently, while the pathfinding module uses the graph to explore locations and calculate routes.

The console application and graphical interface provide users with access to the system's features.

## 2. Data Representation

The system uses dictionaries and lists to store location and trail information.

### Location records

Each location is represented using a dictionary containing its information.

Example:

```python
{
    "location_id": "L01",
    "name": "Main Convention Hall",
    "type": "Convention",
    "elevation": 25.0,
    "risk_level": 2
}
```

### Trail records

Each trail is represented using a dictionary containing its connecting locations and travel information.

Example:

```python
{
    "source": "L01",
    "destination": "L02",
    "distance": 3.5,
    "travel_time": 12.0,
    "danger_score": 2.0,
    "status": "open"
}
```

The actual records are stored in two CSV files:

- `convention_locations.csv`: Stores location information.
- `convention_trails.csv`: Stores connections and travel information between locations.

Using dictionaries allows the application to access individual attributes through meaningful keys. Lists are used to store multiple records and support sorting, searching and graph construction.

## 3. Graph Representation

The application represents the convention network using an undirected weighted graph with an adjacency-list structure.

- Each location is represented as a vertex.
- Each trail connecting two locations is represented as an edge.
- Each edge stores distance, travel time and danger score.
- Closed trails are excluded from the active graph.

Example adjacency-list representation:

```python
{
    "L01": {
        "L02": {
            "distance": 3.5,
            "travel_time": 12.0,
            "danger_score": 2.0
        }
    },
    "L02": {
        "L01": {
            "distance": 3.5,
            "travel_time": 12.0,
            "danger_score": 2.0
        }
    }
}
```

An adjacency list is suitable because the application mainly needs to identify the neighbouring locations connected to a particular location.

It also supports efficient graph traversal and route calculation without storing a complete matrix of connections.

## 4. Algorithm Plan

The application implements several sorting, searching and graph algorithms.

### 4.1 Insertion Sort

**Purpose:** Sort location records according to a selected attribute.

- Input: A list of location dictionaries, a sorting key and sorting order.
- Output: A sorted list of location records.
- Main edge cases:
  - Empty list.
  - Single record.
  - Records containing equal values.
  - Ascending and descending order.

### 4.2 Merge Sort

**Purpose:** Sort location records efficiently, particularly when handling larger datasets.

- Input: A list of location dictionaries, a sorting key and sorting order.
- Output: A sorted list of location records.
- Main edge cases:
  - Empty list.
  - Single record.
  - Odd-sized datasets.
  - Duplicate values.

### 4.3 Linear Search

**Purpose:** Find location records matching a specified search value.

- Input: A list of location records, a search key and target value.
- Output: A list containing all matching records.
- Main edge cases:
  - Target exists.
  - Target does not exist.
  - Empty dataset.
  - Multiple matching records.

### 4.4 Binary Search

**Purpose:** Find matching location records efficiently from data sorted in ascending order.

- Input: An ascending-sorted list of location records, a search key and target value.
- Output: A list containing all matching records.
- Main edge cases:
  - Target exists.
  - Target does not exist.
  - Empty dataset.
  - Multiple matching records.

### 4.5 Depth-First Search (DFS)

**Purpose:** Explore reachable locations by visiting one branch as deeply as possible before backtracking.

- Input: A graph and starting location.
- Output: A list of reachable locations in DFS visitation order.
- Main edge cases:
  - Invalid starting location.
  - Isolated location.
  - Cycles in the graph.
  - Disconnected locations.

### 4.6 Breadth-First Search (BFS)

**Purpose:** Find a route between two locations using the fewest number of edges.

- Input: A graph, starting location and destination.
- Output: A path containing the sequence of locations, or an empty list if no route exists.
- Main edge cases:
  - Starting location equals destination.
  - No available route.
  - Invalid location.
  - Multiple possible shortest paths.

### 4.7 Dijkstra's Algorithm

**Purpose:** Find the minimum-cost route between two locations based on a selected weight.

The system supports three optimization criteria:

- Distance.
- Travel time.
- Danger score.

- Input: A weighted graph, starting location, destination and selected weight.
- Output: The minimum-cost path and its total cost.
- Main edge cases:
  - Starting location equals destination.
  - No available route.
  - Invalid location.
  - Disconnected graph.

Dijkstra's algorithm is appropriate because the edge weights used by the application are non-negative.

## 5. Integration Plan

The application follows a modular structure.

The main workflow is:

1. Load location and trail data from CSV files.
2. Validate the loaded records.
3. Construct the graph using the adjacency-list representation.
4. Display the available features through the console menu or graphical interface.
5. Allow users to sort and search location records.
6. Allow users to explore the network using DFS and BFS.
7. Allow users to calculate minimum-cost routes using Dijkstra's algorithm.
8. Allow users to update trail statuses.

### Trail status management

When a user closes or reopens a trail, the system updates the trail record and reconstructs the graph.

Closed trails are excluded from the updated graph, while reopened trails become available for route calculations again.

This ensures that subsequent DFS, BFS and Dijkstra operations use the latest trail information.

## 6. Testing Plan

The application is tested using functional tests, edge cases and performance experiments.

| Test ID | Test description | Expected result |
|---|---|---|
| T01 | Load location CSV file | Location records are loaded successfully. |
| T02 | Load trail CSV file | Trail records are loaded successfully. |
| T03 | Sort locations using insertion sort | Records appear in the selected order. |
| T04 | Sort locations using merge sort | Records appear in the selected order. |
| T05 | Search for an existing location using linear search | Matching records are returned. |
| T06 | Search for an existing location using binary search | Matching records are returned from sorted data. |
| T07 | Explore locations using DFS | Reachable locations are returned in DFS order. |
| T08 | Find a route using BFS | A path with the fewest edges is returned. |
| T09 | Find a minimum-distance route using Dijkstra | The minimum-distance route and cost are returned. |
| T10 | Close an existing trail | The trail is excluded from the updated graph. |
| T11 | Reopen a closed trail | The trail becomes available in the updated graph. |
| T12 | Search for a nonexistent location | An empty result is returned. |
| T13 | Find a route to an unreachable location | No route is returned. |
| T14 | Test an empty dataset | Algorithms handle the input without crashing. |
| T15 | Compare sorting and searching performance | Execution time and key accesses are recorded for different dataset sizes. |

### Performance experiment

The performance experiment compares:

- Insertion Sort and Merge Sort.
- Linear Search and Binary Search.

Three dataset sizes are used: 100, 1,000 and 10,000 records.

Execution time and key accesses are measured to examine how algorithm performance changes as dataset size increases.


## 7. Team Responsibilities

The project development responsibilities were divided among four team members according to the main system modules and functionalities. Each member was assigned specific programming tasks to support the development of the Fandom Convention Quest application.

| Member | Main Responsibility | Assigned Tasks | Python Files |
|---|---|---|---|
| Member 1: AHMAD HAFIZULAZMI BIN HASHIM | Data Loading and Dataset Generation | Develop the data loading module to read location and trail information from CSV files. Implement the dataset generator to create datasets containing 100, 1,000 and 10,000 locations for testing and performance experiments. | `data_loader.py`, `dataset_generator.py` |
| Member 2: MUHAMMAD HAKIMI BIN ZULFAHMI | Sorting and Searching Algorithms | Implement Insertion Sort and Merge Sort to organize location records. Develop Linear Search and Binary Search to retrieve matching location records. Test the algorithms and compare their performance using different dataset sizes. | `sorting.py`, `searching.py` |
| Member 3: MUHAMMAD ANIQ ILYAS BIN MOHAMMED YUSSOP | Graph Representation and Pathfinding Algorithms | Design and implement the undirected weighted adjacency-list graph. Develop Depth-First Search (DFS), Breadth-First Search (BFS) and Dijkstra's algorithm. Support different route optimization criteria, including distance, travel time and danger score. | `graph.py`, `pathfinding.py` |
| Member 4: CHUA YU JING | Graphical User Interface and System Integration | Develop the Tkinter graphical user interface and integrate the system modules. Implement the application pages and user interactions, including Dashboard, Graph Visualization, Dataset Management, Explore Locations, Search and Sort, Route Finder, Trail Management and Performance Analysis. | `main_gui.py`, `main.py` |

### Team Collaboration

Although the programming responsibilities were divided among individual members, the development of the application required collaboration and integration between the modules.

- **Module Integration:** The team combined the data loading, sorting, searching, graph and pathfinding modules into the application.
- **Testing and Debugging:** Members participated in checking application functionality, identifying errors and verifying the correctness of the implemented algorithms.
- **Performance Evaluation:** The team conducted experiments using different dataset sizes to compare sorting and searching algorithm performance.
- **Documentation:** Team members contributed to preparing and reviewing the project documentation, including the Design Document, Testing Document, README and Expedition Log.

All team members were responsible for understanding their respective contributions and the overall functionality of the integrated system. The final application was reviewed and tested to ensure that the implemented features worked together as intended.
