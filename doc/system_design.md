# Smart Delivery Route Optimization System

## Phase 1: Data Structure Selection and System Design

### 1. Problem Definition

The Smart Delivery Route Optimization System is designed to compute efficient delivery paths and scheduling strategies using graph and optimization algorithms.

The system represents delivery locations as a graph, calculates shortest paths, applies greedy approaches for delivery scheduling, and presents optimized routes and performance metrics.

### 2. Selected Data Structures

#### 2.1 Graph
- Represents delivery locations as vertices.
- Represents roads as weighted edges.
- Stores distances between connected locations.
- Implementation: Adjacency List using Python Dictionary.

#### 2.2 Priority Queue / Min Heap
- Processes locations according to their smallest known distance.
- Supports shortest-path computation.
- Implementation: Python heapq module.

#### 2.3 Arrays
- Stores delivery locations.
- Maintains delivery requests and calculated routes.
- Implementation: Python Lists.

#### 2.4 Hashing
- Stores location information using unique location IDs.
- Provides efficient location lookup.
- Implementation: Python Dictionary.

### 3. Selected Algorithms

#### 3.1 Dijkstra's Shortest-Path Algorithm

Calculates the shortest distance between a starting location and other reachable locations using a weighted graph and priority queue.

#### 3.2 Greedy Scheduling Algorithm

Selects the nearest reachable pending delivery from the current location and repeats the process until all reachable deliveries have been scheduled.

### 4. System Workflow

1. Accept delivery locations and road distances.
2. Create the graph using an adjacency list.
3. Store location details using hashing.
4. Calculate shortest paths using Dijkstra's algorithm.
5. Determine delivery order using greedy scheduling.
6. Store delivery sequences and routes in arrays.
7. Display optimized routes and performance metrics.

### 5. Expected System Output

- Delivery locations and road connections.
- Shortest path between selected locations.
- Shortest distance.
- Greedy delivery scheduling sequence.
- Optimized delivery route.
- Performance metrics.

### 6. Conclusion

The selected data structures and algorithms provide the foundation for implementing an integrated Smart Delivery Route Optimization System. Graphs represent road networks, heaps support shortest-path processing, arrays manage delivery information, and hashing provides efficient location lookup.


## Phase 3: Optimization and Complexity Analysis

### 1. Time Complexity

| Operation | Time Complexity         | Explanation |
|---|-------------------------|---|
| Add Location | O(1) average            | Dictionary insertion |
| Add Route | O(1) average            | Adjacency list insertion |
| Display Graph | O(V + E)                | Visits all locations and roads |
| Dijkstra's Algorithm | O((V + E) log V)        | Uses adjacency list and min heap |
| Greedy Delivery Scheduling | O(K² × (V + E) × log V) | Runs Dijkstra for each pending delivery at every selection step |

**Greedy Scheduling Complexity Explanation:**

At each iteration, the algorithm checks every remaining delivery city by calling Dijkstra's shortest-path algorithm. For K delivery cities, the total number of Dijkstra calls is K + (K-1) + ... + 1 = K(K+1)/2. Therefore, the worst-case time complexity is O(K² × (V + E) × log V).

Here:
- V = Number of locations (vertices).
- E = Number of road connections (edges).
- K = Number of delivery locations.

### 2. Space Complexity

| Data Structure / Algorithm | Space Complexity | Purpose |
|---|---|---|
| Adjacency List | O(V + E) | Stores locations and roads |
| Location Dictionary | O(V) | Maps location IDs to city names |
| Priority Queue | O(V) | Stores pending shortest-distance entries, up to O(E) in a general execution |
| Distance Dictionary | O(V) | Stores shortest known distances |
| Greedy Scheduler | O(K + V) | Stores pending deliveries and route information |

### 3. Justification of Data Structures

**Graph (Adjacency List):**
An adjacency list stores only existing road connections. It is memory-efficient for sparse delivery networks.

**Priority Queue (Min Heap):**
The heapq module efficiently selects the location with the smallest tentative distance during Dijkstra's algorithm.

**Arrays (Python Lists):**
Lists store delivery locations and route sequences in an ordered manner.

**Hashing (Python Dictionaries):**
Dictionaries provide efficient average-case lookup of locations and their connections.

### 4. Optimization Conclusion

The system uses an adjacency list and a min heap to efficiently calculate shortest paths. The greedy scheduling algorithm selects the nearest reachable pending delivery at each step.

Benchmarking was performed with graphs containing 10, 50, 100, 250, and 500 locations. The observed runtime generally increased with graph size.

The implementation is suitable for demonstrating route optimization concepts in small and medium-sized delivery networks.
