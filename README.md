# \# Design Document

# \## Six Degrees of Anything: Fandom Convention Quest

# 

# \*\*Course:\*\* BWS21103 Data Structures and Algorithms

# \*\*Project:\*\* Lost in the Wild (Fandom Convention Quest Theme)

# 

# \---

# 

# \## 1. Project Overview

# 

# Six Degrees of Anything: Fandom Convention Quest is a console-based application that helps users explore locations and find routes between different destinations.

# 

# The application represents locations as vertices and trails as weighted edges in an undirected graph. Users can explore connected locations, find routes, search for locations, sort location records, and respond to trail disruptions by closing or reopening trails.

# 

# The system demonstrates fundamental data structures and algorithms, including sorting, searching, graph traversal, and shortest-path algorithms.

# 

# \## 2. Project Objectives

# 

# The main objectives are:

# 

# 1\. Implement insertion sort and merge sort to organize location records.

# 2\. Implement linear search and binary search to locate specific records.

# 3\. Represent the trail network using an undirected weighted adjacency list.

# 4\. Apply DFS and BFS for graph traversal and route exploration.

# 5\. Apply Dijkstra's algorithm to find optimal routes based on different criteria.

# 6\. Support dynamic trail closure and reopening.

# 7\. Compare algorithm performance using different dataset sizes.

# 

# \## 3. System Architecture and Module Design

# 

# The application is divided into six main Python modules.

# 

# | Module | Main responsibility |

# |---|---|

# | `main.py` | Provides the interactive console menu and connects all modules. |

# | `data\\\_loader.py` | Loads and validates location and trail CSV files. |

# | `graph.py` | Builds the adjacency-list graph and updates trail status. |

# | `sorting.py` | Implements insertion sort and merge sort. |

# | `searching.py` | Implements linear search and binary search. |

# | `pathfinding.py` | Implements DFS, BFS, Dijkstra, and path cost calculation. |

# 

# \### 3.1 Data Loading

# 

# The system reads two CSV files:

# 

# \- `locations.csv`: Stores location information.

# \- `trails.csv`: Stores connections and their associated weights.

# 

# Location records contain identifiers, names, types, elevations, risk levels, and available supplies.

# 

# Trail records contain source and destination identifiers, distance, travel time, danger score, and status.

# 

# The data loader converts numeric values into appropriate numeric types and validates important fields.

# 

# \### 3.2 Graph Representation

# 

# The trail network uses an undirected weighted adjacency list implemented with Python dictionaries.

# 

# Each location is represented as a vertex. Each open trail is represented as an edge connecting two vertices.

# 

# Every edge stores three weights:

# 

# \- Distance

# \- Travel time

# \- Danger score

# 

# Closed trails are excluded from the graph, while isolated locations remain represented as vertices.

# 

# \## 4. Data Structures Used

# 

# | Data structure | Application |

# |---|---|

# | List | Stores location records, trails, sorting results, and routes. |

# | Dictionary | Stores location information and graph adjacency lists. |

# | Set | Tracks visited vertices during graph traversal. |

# | Stack | Supports depth-first search. |

# | Queue | Supports breadth-first search. |

# | Priority queue (`heapq`) | Supports Dijkstra's algorithm. |

# 

# \## 5. Algorithms Implemented

# 

# \### 5.1 Sorting Algorithms

# 

# \*\*Insertion Sort\*\*

# 

# Builds a sorted list by inserting each record into its correct position.

# 

# \- Best case: O(n)

# \- Average case: O(n²)

# \- Worst case: O(n²)

# 

# \*\*Merge Sort\*\*

# 

# Divides the records into smaller portions, sorts them recursively, and merges the results.

# 

# \- Best case: O(n log n)

# \- Average case: O(n log n)

# \- Worst case: O(n log n)

# 

# Both algorithms support ascending and descending order and preserve the original input list.

# 

# \### 5.2 Searching Algorithms

# 

# \*\*Linear Search\*\*

# 

# Checks each record sequentially until all matching records have been found.

# 

# \- Best case: O(1)

# \- Average case: O(n)

# \- Worst case: O(n)

# 

# \*\*Binary Search\*\*

# 

# Repeatedly divides an ascending-sorted list into halves to locate matching records.

# 

# \- Best case: O(1)

# \- Average case: O(log n)

# \- Worst case: O(log n)

# 

# Binary search requires records to be sorted in ascending order using the same search key.

# 

# \### 5.3 Graph Traversal Algorithms

# 

# \*\*Depth-First Search (DFS)\*\*

# 

# Uses a stack to explore reachable locations by following one branch before backtracking.

# 

# Time complexity: O(V + E)

# 

# \*\*Breadth-First Search (BFS)\*\*

# 

# Uses a queue to explore locations level by level. It finds a route with the fewest edges in an unweighted graph.

# 

# Time complexity: O(V + E)

# 

# \### 5.4 Dijkstra's Algorithm

# 

# Dijkstra's algorithm finds the minimum-cost route between two locations using non-negative edge weights.

# 

# The application supports three optimization criteria:

# 

# 1\. Distance

# 2\. Travel time

# 3\. Danger score

# 

# A priority queue is used to process the location with the lowest known accumulated cost.

# 

# With an adjacency list and binary heap, the time complexity is O((V + E) log V).

# 

# \## 6. Dynamic Trail Management

# 

# The application allows users to close or reopen a trail.

# 

# When a trail status changes:

# 

# 1\. The selected trail record is updated.

# 2\. The graph is rebuilt using the updated trail information.

# 3\. Closed trails are excluded from the new graph.

# 4\. The route is recalculated to determine whether the destination remains reachable.

# 

# This allows the system to respond to changes in the trail network.

# 

# \## 7. User Interface Design

# 

# The application uses a console-based menu.

# 

# Users can:

# 

# 1\. Display locations and trails.

# 2\. Sort location records.

# 3\. Search for locations.

# 4\. Explore reachable locations using DFS.

# 5\. Find routes using BFS.

# 6\. Find optimal routes using Dijkstra's algorithm.

# 7\. Close or reopen trails.

# 8\. Run performance experiments.

# 9\. Exit the application.

# 

# The menu provides a simple way to access the system's functionality without requiring a graphical user interface.

# 

# \## 8. Performance Evaluation

# 

# The application includes a performance experiment using datasets of approximately 100, 1,000, and 10,000 records.

# 

# The experiment compares:

# 

# \- Insertion Sort and Merge Sort.

# \- Linear Search and Binary Search.

# 

# Execution time is measured using Python's `time.perf\\\_counter()`.

# 

# An additional operation measure is collected to support comparison between algorithms.

# 

# Actual results and analysis will be documented in the project report after the experiment is executed.

# 

# \## 9. Conclusion

# 

# The project combines sorting, searching, graph representation, and pathfinding algorithms in one integrated console application.

# 

# The system demonstrates how different data structures and algorithms can solve practical problems involving data organization, location discovery, route planning, and changing network conditions.

