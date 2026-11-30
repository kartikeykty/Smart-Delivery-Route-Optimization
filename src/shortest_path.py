import heapq

class ShortestPath:
    def __init__(self, delivery_graph):
        self.delivery_graph = delivery_graph

    def find_shortest_path(self, start_city, end_city):
        graph = self.delivery_graph.graph
        locations = self.delivery_graph.locations
        city_to_id = {
            name.strip().casefold(): location_id
            for location_id, name in locations.items()
        }
        start_city = start_city.strip().casefold()
        end_city = end_city.strip().casefold()

        if start_city not in city_to_id:
            raise ValueError("Starting city does not exist.")

        if end_city not in city_to_id:
            raise ValueError("Destination city does not exist.")

        start = city_to_id[start_city]
        end = city_to_id[end_city]
        distances = {
            location: float("inf")
            for location in graph
        }
        previous = {}
        distances[start] = 0
        priority_queue = [(0, start)]

        while priority_queue:
            current_distance, current = heapq.heappop(
                priority_queue
            )
            if current_distance > distances[current]:
                continue

            if current == end:
                break

            for neighbour, road_distance in graph[current]:
                new_distance = (
                    current_distance + road_distance
                )

                if new_distance < distances[neighbour]:
                    distances[neighbour] = new_distance
                    previous[neighbour] = current
                    heapq.heappush(
                        priority_queue,
                        (new_distance, neighbour)
                    )
        if distances[end] == float("inf"):
            return None, float("inf")
        path = []
        current = end

        while current != start:
            path.append(locations[current])
            current = previous[current]
        path.append(locations[start])
        path.reverse()
        return path, distances[end]

if __name__ == "__main__":
    from graph import DeliveryGraph
    delivery_graph = DeliveryGraph()
    delivery_graph.add_location("A", "Delhi")
    delivery_graph.add_location("B", "Jaipur")
    delivery_graph.add_location("C", "Agra")
    delivery_graph.add_location("D", "Chandigarh")
    delivery_graph.add_location("E", "Lucknow")

    delivery_graph.add_road("A", "B", 4)
    delivery_graph.add_road("A", "C", 2)
    delivery_graph.add_road("B", "C", 1)
    delivery_graph.add_road("B", "D", 5)
    delivery_graph.add_road("C", "D", 8)
    delivery_graph.add_road("C", "E", 10)
    delivery_graph.add_road("D", "E", 2)
    shortest_path = ShortestPath(delivery_graph)

    print("\n========== DIJKSTRA SHORTEST PATH ==========")
    start_city = input("Enter starting city: ")
    end_city = input("Enter destination city: ")
    try:
        path, distance = shortest_path.find_shortest_path(
            start_city, end_city
        )
        if path is None:
            print("\nNo route exists between these cities.")
        else:
            print("\nShortest Route:")
            print(" -> ".join(path))

            print(f"\nShortest Distance: {distance} km")
    except ValueError as error:
        print("\nERROR:", error)
