class GreedyScheduler:

    def __init__(self, shortest_path):
        self.shortest_path = shortest_path

    def optimize_delivery_order(self, start_city, delivery_cities):
        pending_deliveries = delivery_cities.copy()
        current_city = start_city
        optimized_route = [start_city]
        total_distance = 0
        delivery_legs = []
        unreachable_cities = []

        while pending_deliveries:
            nearest_city = None
            nearest_path = None
            shortest_distance = float("inf")

            for city in pending_deliveries:
                path, distance = (
                    self.shortest_path.find_shortest_path(
                        current_city, city
                    )
                )

                if path is not None and distance < shortest_distance:
                    nearest_city = city
                    nearest_path = path
                    shortest_distance = distance

            if nearest_city is None:
                unreachable_cities = pending_deliveries.copy()
                break
            delivery_legs.append(
                (current_city, nearest_city, shortest_distance)
            )
            optimized_route.extend(nearest_path[1:])
            total_distance += shortest_distance
            current_city = nearest_city
            pending_deliveries.remove(nearest_city)

        return (
            optimized_route,
            total_distance,
            delivery_legs,
            unreachable_cities
        )

if __name__ == "__main__":
    from graph import DeliveryGraph
    from shortest_path import ShortestPath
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
    scheduler = GreedyScheduler(shortest_path)
    print("\n========== GREEDY DELIVERY SCHEDULING ==========")
    start_city = input("Enter starting city: ")
    delivery_input = input("Enter delivery cities separated by commas: ")
    delivery_cities = [
        city.strip()
        for city in delivery_input.split(",")
        if city.strip()
    ]

    try:
        if not delivery_cities:
            raise ValueError("Enter at least one delivery city.")

        if len(set(city.casefold() for city in delivery_cities)) != len(delivery_cities):
            raise ValueError("Duplicate delivery cities are not allowed.")
        route, distance, legs, unreachable = (
            scheduler.optimize_delivery_order(
                start_city, delivery_cities
            )
        )
        print("\nOptimized Delivery Route:")
        print(" -> ".join(route))
        print("\nDelivery Sequence:")

        for number, (source, destination, leg_distance) in enumerate(
            legs, start=1
        ):
            print(
                f"{number}. {source} -> {destination}: "
                f"{leg_distance} km"
            )
        print(f"\nTotal Distance: {distance} km")
        if unreachable:
            print("\nUnreachable Delivery Cities:")
            print(", ".join(unreachable))
    except ValueError as error:
        print("\nERROR:", error)
