# Smart Delivery Route Optimization System

## Project Overview
The Smart Delivery Route Optimization System is a Python-based application that helps optimize delivery routes between multiple locations using Data Structures and Algorithms.

The system uses a graph to represent locations and roads, Dijkstra's algorithm to find the shortest path, and a Greedy algorithm to optimize delivery order.

## Features
- Add delivery locations dynamically.
- Add bidirectional roads with distances.
- Display the graph using an adjacency list.
- Find the shortest path using Dijkstra's algorithm.
- Optimize delivery order using a Greedy scheduling algorithm.
- Display all reachable routes from a starting city.
- Show system performance metrics.
- Visualize optimized delivery routes using Matplotlib.
- Validate inputs and handle disconnected locations.

## Data Structures Used
- **Graph (Adjacency List):** Represents locations and roads.
- **Priority Queue (Min Heap):** Used by Dijkstra's algorithm through Python's `heapq`.
- **Arrays/Lists:** Store paths, delivery locations, and route sequences.
- **Hashing (Dictionary):** Stores location IDs, names, and graph connections.

## Algorithms Used
- **Dijkstra's Algorithm:** Finds the shortest path between two locations.
- **Greedy Algorithm:** Selects the nearest reachable pending delivery location.

## Project Structure

```text
DSA/
├── doc/
│   ├── system_design.md
│   └── final_report.md
├── screenshots/
├── src/
│   ├── graph.py
│   ├── shortest_path.py
│   ├── scheduler.py
│   ├── main.py
│   ├── benchmark.py
│   ├── route_visualization.py
│   └── test-system.py
└── README.md
```

## Requirements
- Python 3
- Matplotlib

Install Matplotlib using:

```bash
pip install matplotlib
```

## How to Run

1. Open the project in PyCharm.
2. Ensure the required Python package is installed.
3. Open the `src` folder.
4. Run `main.py`.
5. Follow the menu displayed in the terminal.

## Main Menu

1. Add Location
2. Add Route
3. Show Graph
4. Find Shortest Path (Dijkstra)
5. Optimize Delivery Order (Greedy)
6. Show All Routes from Starting City
7. Performance Metrics
8. Exit

## Testing

The project includes six automated test cases covering:
- Valid shortest path.
- Bidirectional road connections.
- Invalid city input.
- Disconnected graph.
- Zero-distance road.
- Duplicate location.

## Performance Analysis

The benchmarking module tests graph sizes of 10, 50, 100, 250, and 500 locations. Detailed results and complexity analysis are available in `doc/final_report.md`.

## Route Visualization

Matplotlib is used to display the delivery network and highlight the optimized route.

## Real-World Applications
- Courier and parcel delivery services.
- E-commerce logistics.
- Warehouse distribution.
- Local delivery planning.
- Transportation route planning.

## Author
DSA Capstone Project