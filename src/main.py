from graph import DeliveryGraph
from shortest_path import ShortestPath
from scheduler import GreedyScheduler
from route_visualization import visualize_route

delivery_graph = DeliveryGraph()
shortest_path = ShortestPath(delivery_graph)
scheduler = GreedyScheduler(shortest_path)
city_ids = {}

def get_city_id(city_name):
    city_key = city_name.strip().casefold()

    if city_key not in city_ids:
        raise ValueError("City does not exist. Add the city first.")
    return city_ids[city_key]

def add_location():
    city_name = input("Enter city name: ").strip()

    if not city_name:
        print("ERROR: City name cannot be empty.")
        return
    city_key = city_name.casefold()

    if city_key in city_ids:
        print("ERROR: This city already exists.")
        return
    location_id = f"L{len(city_ids) + 1}"
    delivery_graph.add_location(location_id, city_name)
    city_ids[city_key] = location_id
    print(f"Location '{city_name}' added successfully.")

def add_route():
    source = input("Enter source city: ").strip()
    destination = input("Enter destination city: ").strip()
    try:
        source_id = get_city_id(source)
        destination_id = get_city_id(destination)
        distance = float(input("Enter road distance in km: "))
        delivery_graph.add_road(
            source_id, destination_id, distance
        )
        print("Bidirectional road added successfully.")
    except ValueError as error:
        print("ERROR:", error)

def show_graph():

    if not city_ids:
        print("No locations available. Add locations first.")
        return
    delivery_graph.display_graph()

def find_shortest_route():
    start_city = input("Enter starting city: ").strip()
    end_city = input("Enter destination city: ").strip()
    try:
        path, distance = shortest_path.find_shortest_path(
            start_city, end_city
        )
        if path is None:
            print("No route exists between these cities.")
        else:
            print("\nShortest Route:")
            print(" -> ".join(path))
            print(f"Shortest Distance: {distance} km")
    except ValueError as error:
        print("ERROR:", error)

def optimize_delivery():
    start_city = input("Enter starting city: ").strip()
    delivery_input = input(
        "Enter delivery cities separated by commas: "
    )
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
        if route:
            visualize_route(delivery_graph, route)
    except ValueError as error:
        print("ERROR:", error)

def show_all_routes():
    start_city = input("Enter starting city: ").strip()

    try:
        get_city_id(start_city)
        print(f"\n========== ROUTES FROM {start_city.upper()} ==========")

        for city_name in delivery_graph.locations.values():
            if city_name.casefold() == start_city.casefold():
                continue

            path, distance = shortest_path.find_shortest_path(
                start_city, city_name
            )

            if path is None:
                print(f"{city_name}: No route available")
            else:
                print(
                    f"{city_name}: {' -> '.join(path)} "
                    f"({distance} km)"
                )
    except ValueError as error:
        print("ERROR:", error)

def performance_metrics():
    total_locations = len(delivery_graph.graph)
    total_roads = sum(
        len(connections)
        for connections in delivery_graph.graph.values()
    ) // 2

    print("\n========== PERFORMANCE METRICS ==========")
    print(f"Total Locations: {total_locations}")
    print(f"Total Bidirectional Roads: {total_roads}")
    print("Shortest Path Algorithm: Dijkstra")
    print("Scheduling Algorithm: Greedy")
    print("Graph Representation: Adjacency List")
    print("Priority Queue: Min Heap (heapq)")
    print("\nDetailed runtime benchmarking will be added in Phase 3.")

def main():
    while True:
        print("\n============================================")
        print("     SMART DELIVERY ROUTE OPTIMIZATION")
        print("============================================")
        print("1. Add Location")
        print("2. Add Route")
        print("3. Show Graph")
        print("4. Find Shortest Path (Dijkstra)")
        print("5. Optimize Delivery Order (Greedy)")
        print("6. Show All Routes from Starting City")
        print("7. Performance Metrics")
        print("8. Exit")
        print("============================================")
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "1":
            add_location()
        elif choice == "2":
            add_route()
        elif choice == "3":
            show_graph()
        elif choice == "4":
            find_shortest_route()
        elif choice == "5":
            optimize_delivery()
        elif choice == "6":
            show_all_routes()
        elif choice == "7":
            performance_metrics()
        elif choice == "8":
            print("\nThank you for using the Delivery Route System!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")

if __name__ == "__main__":
    main()
