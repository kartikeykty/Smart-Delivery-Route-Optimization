
# SMART DELIVERY ROUTE OPTIMIZATION SYSTEM

## 1. Introduction

The Smart Delivery Route Optimization System is a Python-based application designed to find shortest routes between cities and optimize delivery sequences.

The system uses graph data structures and algorithms to represent a road network, calculate shortest paths and schedule deliveries efficiently.

## 2. Project Objectives

- Represent delivery locations and roads using a graph.
- Implement Dijkstra's shortest path algorithm.
- Use a Greedy algorithm for delivery scheduling.
- Apply appropriate data structures.
- Analyze algorithm performance.
- Validate the system through test cases.
- Visualize optimized delivery routes.

## 3. Data Structures Used

### Graph
An adjacency list represents cities and their bidirectional road connections.

### Priority Queue / Min Heap
Python's heapq module is used in Dijkstra's algorithm to select the next location with the smallest tentative distance.

### Arrays / Lists
Python lists store delivery sequences and route information.

### Hashing
Python dictionaries provide efficient location lookup and graph representation.

## 4. Algorithms Implemented

### Dijkstra's Shortest Path Algorithm

Dijkstra's algorithm calculates the shortest distance between a starting city and a destination city using road distances.

### Greedy Delivery Scheduling

The Greedy algorithm repeatedly selects the nearest reachable pending delivery location and updates the delivery route.

## 5. System Implementation

The project is implemented in Python using PyCharm.

Main modules:

- graph.py – Graph creation and road management.
- shortest_path.py – Dijkstra's algorithm.
- scheduler.py – Greedy delivery scheduling.
- main.py – Integrated menu-driven application.
- benchmark.py – Runtime benchmarking.
- test-system.py – Automated test cases.
- route_visualization.py – Route visualization using Matplotlib.

## 6. Performance Benchmarking

Runtime benchmarking was performed using different graph sizes.

| Locations | Road Entries | Runtime (seconds) |
|---:|---:|---:|
| 10 | 54 | 0.00003550 |
| 50 | 296 | 0.00005740 |
| 100 | 594 | 0.00012410 |
| 250 | 1484 | 0.00048430 |
| 500 | 2996 | 0.00062730 |

The observed runtime generally increases with graph size.

These measurements represent one benchmark run and may vary depending on system performance.

## 7. Complexity Analysis

### Time Complexity

| Operation | Complexity           |
|---|----------------------|
| Add Location | O(1) average         |
| Add Route | O(1) average         |
| Display Graph | O(V + E)             |
| Dijkstra's Algorithm | O((V + E) log V)     |
| Greedy Scheduling | (O(K^2 * (V+E)logV)) |

The Greedy scheduling algorithm evaluates all remaining delivery cities during each iteration. Since it runs Dijkstra's algorithm for every pending city, the total number of shortest-path computations is K(K+1)/2. Therefore, its worst-case time complexity is O(K² × (V+E) × log V).
Where:

- V = Number of locations.
- E = Number of roads.
- K = Number of delivery locations.

### Space Complexity

| Component | Complexity |
|---|---|
| Adjacency List | O(V + E) |
| Location Dictionary | O(V) |
| Dijkstra Distance Dictionary | O(V) |
| Priority Queue | O(E) worst case with lazy heap entries |
| Greedy Scheduler | O(K + V + E) including route and graph storage |

## 8. Testing and Validation

Six automated test cases were successfully executed.

| Test Case | Result |
|---|---|
| Valid shortest path | PASS |
| Bidirectional route | PASS |
| Invalid city | PASS |
| Disconnected graph | PASS |
| Zero-distance road | PASS |
| Duplicate location | PASS |

Additional manual tests:

- Negative road distance.
- Invalid text as distance.
- Duplicate route.
- Duplicate location.
- Invalid starting city.
- Invalid destination city.
- Invalid menu choice.
- Same starting and destination city.

All six automated tests passed successfully.

## 9. Route Visualization

Matplotlib is used to visualize the delivery network.

The visualization displays:

- Delivery locations.
- Road connections.
- Road distances.
- Optimized delivery route highlighted in red.

## 10. Real-World Applications

The system can be applied to:

1. Courier and parcel delivery services.
2. E-commerce delivery management.
3. Logistics and transportation planning.
4. Warehouse distribution networks.
5. City-based delivery operations.

## 11. Conclusion

The Smart Delivery Route Optimization System demonstrates the practical application of data structures and algorithms in route planning.

The project integrates graphs, hashing, lists, priority queues, Dijkstra's algorithm and Greedy scheduling into one menu-driven Python application.

Benchmarking, testing and route visualization demonstrate the implementation and performance of the system.
