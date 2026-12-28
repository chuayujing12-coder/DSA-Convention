# Testing Document: Six Degrees of Anything – Fandom Convention Quest

**Course:** BWS21103 Data Structures and Algorithms

## 1. Introduction

This document describes the testing process carried out for the Fandom Convention Quest application.

The purpose of testing is to verify that the application functions correctly, handles different input conditions and produces reliable results.

Testing covers data loading, sorting, searching, graph traversal, pathfinding, trail management, graphical interface functionality and performance.

## 2. Testing Environment

| Item | Description |
|---|---|
| Programming language | Python |
| Python version | 3.13.5 |
| GUI framework | Tkinter |
| Data format | CSV |
| Graph representation | Undirected weighted adjacency list |
| Test dataset | 15 locations and 24 trails |

## 3. Functional Testing

| Test ID | Test description | Expected result | Actual result | Status |
|---|---|---|---|---|
| T01 | Load location data | 15 locations loaded successfully | 15 locations loaded | Pass |
| T02 | Load trail data | 24 trails loaded successfully | 24 trails loaded | Pass |
| T03 | Display locations | Location records displayed correctly | [Record result] | [Pass/Fail] |
| T04 | Sort locations using Insertion Sort | Records sorted in selected order | [Record result] | [Pass/Fail] |
| T05 | Sort locations using Merge Sort | Records sorted in selected order | [Record result] | [Pass/Fail] |
| T06 | Search using Linear Search | Matching records returned | [Record result] | [Pass/Fail] |
| T07 | Search using Binary Search | Matching records returned | [Record result] | [Pass/Fail] |
| T08 | Perform DFS | Reachable locations displayed in DFS order | [Record result] | [Pass/Fail] |
| T09 | Perform BFS | Route with the fewest edges returned | [Record result] | [Pass/Fail] |
| T10 | Perform Dijkstra | Minimum-cost route and total cost returned | [Record result] | [Pass/Fail] |
| T11 | Close a trail | Trail removed from active graph | [Record result] | [Pass/Fail] |
| T12 | Reopen a trail | Trail restored to active graph | [Record result] | [Pass/Fail] |
| T13 | Display performance analysis | Performance measurements displayed | [Record result] | [Pass/Fail] |

## 4. Edge Case Testing

| Test ID | Test condition | Expected result | Status |
|---|---|---|---|
| E01 | Search for a nonexistent location | Empty result returned | [Verify] |
| E02 | Search an empty dataset | Empty result returned | [Verify] |
| E03 | Select the same starting and destination location | Valid zero-cost route returned by Dijkstra | [Verify] |
| E04 | Attempt to find a route between disconnected locations | No route returned | [Verify] |
| E05 | Select no trail when updating trail status | Warning message displayed | [Verify] |
| E06 | Enter an invalid starting location for DFS | Appropriate error handling | [Verify] |

## 5. Performance Testing

The application compares Insertion Sort with Merge Sort and Linear Search with Binary Search.

Three dataset sizes were used: 100, 1,000 and 10,000 records.

### 5.1 Sorting performance

| Dataset size | Insertion Sort (seconds) | Merge Sort (seconds) |
|---:|---:|---:|
| 100 | 0.000833 | 0.000281 |
| 1,000 | 0.050221 | 0.003403 |
| 10,000 | 5.202157 | 0.040788 |

### 5.2 Searching performance

| Dataset size | Linear Search (seconds) | Binary Search (seconds) |
|---:|---:|---:|
| 100 | 0.000027 | 0.000010 |
| 1,000 | 0.000159 | 0.000036 |
| 10,000 | 0.001287 | 0.000240 |

### 5.3 Performance analysis

The results show that Merge Sort performs better than Insertion Sort as dataset size increases.

For 10,000 records, Merge Sort completed in approximately 0.041 seconds, while Insertion Sort required approximately 5.202 seconds.

Binary Search also demonstrated better performance than Linear Search in the experiment. However, Binary Search requires the records to be sorted in ascending order before searching.

The results support the expected theoretical time complexities:

- Insertion Sort: O(n²)
- Merge Sort: O(n log n)
- Linear Search: O(n)
- Binary Search: O(log n) for locating a match in sorted data.

The measured execution times may vary depending on computer hardware and background processes.

## 6. Graphical User Interface Testing

The Tkinter graphical interface was tested to ensure that its main pages and navigation functions operate correctly.

| Test ID | GUI feature | Expected result | Status |
|---|---|---|---|
| G01 | Dashboard | Displays application information and statistics | Pass |
| G02 | Explore Locations | Displays location records | Pass |
| G03 | Search & Sort | Allows users to search and sort records | Pass |
| G04 | Route Finder | Allows users to select algorithms and calculate routes | Pass |
| G05 | Trail Management | Allows users to close and reopen trails | Pass |
| G06 | Performance Analysis | Displays performance tables and charts | Pass |
| G07 | Navigation | Allows users to switch between pages | Pass |
| G08 | Scrolling | Allows users to access content beyond the visible area | Pass |

## 7. Testing Evidence

Screenshots are included to demonstrate the application functionality.

| Evidence | Description |
|---|---|
| Figure 1 | Main dashboard showing application statistics |
| Figure 2 | Location records displayed in the GUI |
| Figure 3 | Sorting and searching functionality |
| Figure 4 | DFS and BFS route exploration |
| Figure 5 | Dijkstra route calculation |
| Figure 6 | Trail status management |
| Figure 7 | Performance analysis table and charts |
| Figure 8 | Console application and menu |

*Insert the corresponding screenshots below each figure description.*

## 8. Conclusion

The testing process was conducted to evaluate the correctness and usability of the Fandom Convention Quest application.

Functional testing covered the main modules, including data loading, sorting, searching, graph traversal, pathfinding and trail management. GUI testing also verified the main application pages, navigation and scrolling functionality.

Performance testing demonstrated the differences between the selected sorting and searching algorithms as dataset size increased.

Overall, the tests provide evidence of the application's functionality and performance. Any remaining unverified edge cases should be tested before final submission.
