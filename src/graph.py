class DeliveryGraph:
    def __init__(self):
        self.graph = {}
        self.locations = {}

    def add_location(self, location_id, location_name):
        if location_id in self.graph:
            raise ValueError("Location ID already exists.")

        self.graph[location_id] = []
        self.locations[location_id] = location_name

    def add_road(self, source, destination, distance):
        if source not in self.graph or destination not in self.graph:
            raise ValueError("Both locations must exist.")
        if source == destination:
            raise ValueError("A location cannot connect to itself.")
        if not isinstance(distance, (int, float)) or isinstance(distance, bool):
            raise ValueError("Distance must be a valid number.")
        if distance < 0:
            raise ValueError("Distance cannot be negative.")

        self.graph[source].append((destination, distance))
        self.graph[destination].append((source, distance))
    def display_graph(self):

        print("\n========== DELIVERY ROAD NETWORK ==========")
        for location_id, connections in self.graph.items():
            print(
                f"{location_id} ({self.locations[location_id]})",
                end=" --> "
            )
            if connections:
                for neighbor, distance in connections:
                    print(
                        f"{neighbor} ({distance} km)",
                        end="  "
                    )
            else:
                print("No connected roads", end="")

            print()

if __name__ == "__main__":
    delivery_graph = DeliveryGraph()

    delivery_graph.add_location("A", "Warehouse")
    delivery_graph.add_location("B", "Sector 1")
    delivery_graph.add_location("C", "Sector 2")
    delivery_graph.add_location("D", "Sector 3")
    delivery_graph.add_location("E", "Sector 4")
    delivery_graph.add_road("A", "B", 4)
    delivery_graph.add_road("A", "C", 2)
    delivery_graph.add_road("B", "C", 1)
    delivery_graph.add_road("B", "D", 5)
    delivery_graph.add_road("C", "D", 8)
    delivery_graph.add_road("C", "E", 10)
    delivery_graph.add_road("D", "E", 2)
    delivery_graph.display_graph()
