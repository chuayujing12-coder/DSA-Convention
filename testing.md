# Testing Document: Six Degrees of Anything – Fandom Convention Quest

**Course:** BWS21103 Data Structures and Algorithms

## 1. Introduction

This document describes the testing process for the Fandom Convention Quest application. The purpose of testing is to verify the correctness, functionality, and reliability of the system.

Testing covers data loading, sorting, searching, graph traversal, pathfinding, trail management, GUI functionality, and performance.

## 2. Testing Environment

| Item | Description |
|---|---|
| Programming Language | Python |
| Python Version | 3.13.5 |
| GUI Framework | Tkinter |
| Data Format | CSV |
| Graph Representation | Undirected Weighted Adjacency List |
| Test Dataset | 15 locations and 24 trails |

## 3. Functional Testing

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| T01 | Load location data | 15 locations loaded successfully | 15 locations loaded | Pass |
| T02 | Load trail data | 24 trails loaded successfully | 24 trails loaded | Pass |
| T03 | Display locations | Location records displayed correctly | All location records displayed correctly | Pass |
| T04 | Sort locations using Insertion Sort | Records sorted in selected order | Records sorted correctly | Pass |
| T05 | Sort locations using Merge Sort | Records sorted in selected order | Records sorted correctly | Pass |
| T06 | Search using Linear Search | Matching records returned | Matching records returned correctly | Pass |
| T07 | Search using Binary Search | Matching records returned | Matching records returned correctly | Pass |
| T08 | Perform DFS | Reachable locations displayed in DFS order | Reachable locations displayed correctly | Pass |
| T09 | Perform BFS | Route with fewest edges returned | Shortest route in terms of number of edges returned correctly | Pass |
| T10 | Perform Dijkstra | Minimum-cost route and total cost returned | Minimum-cost route and total cost displayed correctly | Pass |
| T11 | Close a trail | Trail removed from active graph | Trail successfully closed and excluded from route calculations | Pass |
| T12 | Reopen a trail | Trail restored to active graph | Trail successfully reopened and restored to route calculations | Pass |
| T13 | Display performance analysis | Performance measurements displayed | Performance tables and charts displayed correctly | Pass |

## 4. Edge Case Testing

| Test ID | Test Condition | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| E01 | Search for a nonexistent location | Empty result returned | No matching records found | Pass |
| E02 | Search an empty dataset | Empty result returned | Empty result returned without errors | Pass |
| E03 | Select the same starting and destination location | Valid zero-cost route returned by Dijkstra | Starting location returned with zero total cost | Pass |
| E04 | Attempt a route between disconnected locations | No route returned | No route available | Pass |
| E05 | Select no trail when updating trail status | Warning message displayed | Warning message displayed | Pass |
| E06 | Perform DFS starting from an isolated location | Only the starting location should be returned | Only the isolated starting location was displayed as reachable | Pass |

**E06 Explanation:** An isolated location has no connected edges. Therefore, DFS cannot visit any other locations and correctly returns only the starting location.

## 5. Performance Testing

Performance testing was conducted using three dataset sizes: 100, 1,000, and 10,000 records.

### 5.1 Sorting Performance

| Dataset Size | Insertion Sort (seconds) | Merge Sort (seconds) |
|---:|---:|---:|
| 100 | 0.000833 | 0.000281 |
| 1,000 | 0.050221 | 0.003403 |
| 10,000 | 5.202157 | 0.040788 |

### 5.2 Searching Performance

| Dataset Size | Linear Search (seconds) | Binary Search (seconds) |
|---:|---:|---:|
| 100 | 0.000027 | 0.000010 |
| 1,000 | 0.000159 | 0.000036 |
| 10,000 | 0.001287 | 0.000240 |

### 5.3 Performance Analysis

- **Sorting:** Merge Sort performed better than Insertion Sort as the dataset size increased. For 10,000 records, Merge Sort took approximately 0.041 seconds, while Insertion Sort took approximately 5.202 seconds.
- **Searching:** Binary Search was faster than Linear Search in the recorded experiments. However, Binary Search requires the records to be sorted before searching.

The time complexities of the algorithms are:

| Algorithm | Time Complexity |
|---|---|
| Insertion Sort | O(n²) |
| Merge Sort | O(n log n) |
| Linear Search | O(n) |
| Binary Search | O(log n) |

*Note: Execution times may vary depending on hardware specifications and background processes.*

## 6. GUI Testing

| Test ID | GUI Feature | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| G01 | Dashboard | Displays application information and statistics | Information and statistics displayed correctly | Pass |
| G02 | Explore Locations | Displays location records | Location records displayed correctly | Pass |
| G03 | Search & Sort | Allows users to search and sort records | Both functions operated correctly | Pass |
| G04 | Route Finder | Allows users to select algorithms and calculate routes | Route calculations operated correctly | Pass |
| G05 | Trail Management | Allows users to close and reopen trails | Trail status updated correctly | Pass |
| G06 | Performance Analysis | Displays performance tables and charts | Tables and charts displayed correctly | Pass |
| G07 | Navigation | Allows users to switch between pages | Navigation operated correctly | Pass |
| G08 | Scrolling | Allows users to access content beyond the visible area | Scrolling operated correctly | Pass |

## 7. Testing Evidence

The following screenshots provide evidence of the application's functionality.

| Figure | Description |
|---|---|
|- [Dashboard](screenshots/Dashboard.png)| Main dashboard showing application statistics |
| - [Location Display](screenshots/Display.png)| Location records displayed in the GUI |
|- [Search and Sort](screenshots/Search&Sort.png)| Sorting and searching functionality |
|- [Route Finder](screenshots/RouteFinder.png)| DFS and BFS route exploration |
|- [Route Finder](screenshots/RouteFinder.png)| Dijkstra route calculation |
|- [Trail Management](screenshots/Trail_Management.png)| Trail status management |
| - [Performance Analysis](screenshots/Analysis.png)| Performance analysis tables and charts |


## 8. Conclusion

The testing process evaluated the correctness and usability of the Fandom Convention Quest application. Functional testing covered data loading, sorting, searching, graph traversal, pathfinding, and trail management.

GUI testing verified that the application pages, navigation, and scrolling features operated correctly. Edge case testing also confirmed that the system handled situations such as nonexistent searches, disconnected locations, and isolated starting locations.

Performance testing demonstrated the differences between the sorting and searching algorithms as the dataset size increased.

Based on the conducted tests, all functional, edge case, and GUI tests passed. The results indicate that the application performed as expected under the tested conditions.
