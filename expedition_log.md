# Expedition Log

| Date | Member | Problem or decision | AI/tool assistance used | Accepted, modified, or rejected? | Evidence and reason |
|---|---|---|---|---|---|
| 17/12/2026 | Member 1 | Implemented the data loader and dataset generator for loading and preparing location and trail data. | ChatGPT and Python | Modified | Reviewed and adjusted the implementation to ensure location and trail CSV data could be loaded and processed correctly. |
| [19/12/2026] | Member 3 | Selected an adjacency-list representation for the convention trail network. | ChatGPT | Accepted | Suitable for representing connections between locations and checking available routes. |
| [21/12/2026] | Member 2 | Implemented insertion sort and merge sort for sorting location records. | ChatGPT | Modified | Reviewed the implementation and tested ascending and descending order. |
| 21/12/2026 | Member 2 | Implemented linear search and binary search for finding location records. | ChatGPT | Accepted | Both searching algorithms were implemented and tested to retrieve matching location records correctly. |
| [21/12/2026] | Member 3 | Selected DFS, BFS and Dijkstra for route exploration and pathfinding. | ChatGPT | Accepted | Each algorithm provides a different way to explore or calculate routes. |
| [25/12/2026] | Member 3 and 4 | Integrated the graph and pathfinding modules with trail-status management. | ChatGPT | Modified | Rebuilt the graph after changing trail status so route calculations use updated connections. |
| 25/12/2026 | All members | Completed the console application and integrated the main project functionalities. | ChatGPT and Python | Accepted | The console application was completed and its main functions were tested before further GUI development. |
| [26/12/2026] | Member 4 | Developed a Tkinter graphical user interface. | ChatGPT | Modified | Adjusted the layout, navigation and scrolling to improve usability. |
| 27/12/2026 | Member 4 | Added a performance analysis section to display the execution time and key accesses of sorting and searching algorithms using 100, 1,000 and 10,000 records. | ChatGPT and Python testing | Accepted | Allows users to observe and compare the performance of different algorithms across different dataset sizes. |
| 27/12/2026 | Member 4 | Added Dataset Management functionality to allow users to upload their own location and trail CSV files. | ChatGPT | Approved | Provides flexibility for users to test the application using their own datasets instead of only the original project data. |
| 28/12/2026 | Member 4 | Added functions to generate and load location and trail datasets containing 100, 1,000 and 10,000 locations for performance experiments. | ChatGPT and Python testing | Approved | Allows users to generate datasets of different sizes and conduct performance experiments using consistent dataset formats. |
| 28/12/2026 | Member 4 | Added execution-time measurements for each sorting and searching algorithm to allow users to compare their performance directly. | ChatGPT and Python testing | Accepted | Users can view the execution time of Insertion Sort, Merge Sort, Linear Search and Binary Search when working with different dataset sizes, making algorithm performance comparisons easier. |
| [30/12/2026] | Member 1 and 2 | Prepared project documentation and organized testing evidence. | ChatGPT | Modified | Documentation was checked against the actual implemented application. |
| [31/12/2026] | All members | Conducted application testing and performance comparisons. | Python testing and ChatGPT | Accepted | Checked application functions and compared sorting and searching performance. |

## AI-use summary

**1. Which parts were substantially shaped by AI assistance?**

AI assistance was used during algorithm implementation, Python debugging, Tkinter GUI development, documentation preparation and explanation of data structures and algorithms.

**2. Identify one AI suggestion that was incorrect, unsafe, inefficient, or unsuitable.**

An initial GUI layout suggestion caused overlapping interface components because the main content frames were not organized correctly.

**3. How did the team test and correct it?**

The team tested the GUI, identified duplicated frames and incorrect parent-child relationships, then reorganized the layout and implemented a scrollable content area. The GUI was tested again after the correction.

**4. Which core algorithms can each member trace without assistance?**

The coding members should be able to explain the algorithms they implemented, including insertion sort, merge sort, linear search, binary search, DFS, BFS and Dijkstra. All members should understand the overall application workflow.

**5. What human design decision most improved the final system?**

The decision to provide a graphical interface alongside the original application functionality improved accessibility and made the system easier to navigate. Dynamic trail management also allows users to explore routes after trail conditions change.
