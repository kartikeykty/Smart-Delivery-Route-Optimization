import time
import random
import heapq

def generate_graph(size):
    graph = {i: [] for i in range(size)}

    for i in range(size - 1):
        distance = random.randint(1, 20)
        graph[i].append((i + 1, distance))
        graph[i + 1].append((i, distance))
    extra_roads = size * 2

    for _ in range(extra_roads):
        source = random.randint(0, size - 1)
        destination = random.randint(0, size - 1)

        if source != destination:
            distance = random.randint(1, 20)
            graph[source].append((destination, distance))
            graph[destination].append((source, distance))
    return graph


def dijkstra(graph, start):
    distances = {city: float("inf") for city in graph}
    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_city = heapq.heappop(priority_queue)

        if current_distance > distances[current_city]:
            continue
        for neighbor, weight in graph[current_city]:
            new_distance = current_distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )
    return distances

def run_benchmark():
    print("\n========== PERFORMANCE BENCHMARK ==========")
    graph_sizes = [10, 50, 100, 250, 500]
    print(f"{'Locations':<15}{'Road Entries':<18}{'Runtime (seconds)'}")
    print("-" * 55)

    for size in graph_sizes:
        graph = generate_graph(size)
        start_time = time.perf_counter()
        dijkstra(graph, 0)
        end_time = time.perf_counter()
        runtime = end_time - start_time
        road_entries = sum(len(roads) for roads in graph.values())
        print(
            f"{size:<15}{road_entries:<18}{runtime:.8f}"
        )

if __name__ == "__main__":
    run_benchmark()
