import math
import matplotlib.pyplot as plt

def visualize_route(delivery_graph, route):
    locations = delivery_graph.locations
    graph = delivery_graph.graph

    if not route:
        print("No route available for visualization.")
        return
    city_ids = list(locations.keys())
    total_cities = len(city_ids)
    positions = {}

    for index, city_id in enumerate(city_ids):
        angle = 2 * math.pi * index / total_cities
        positions[city_id] = (
            math.cos(angle),
            math.sin(angle)
        )
    name_to_id = {
        name.casefold(): city_id
        for city_id, name in locations.items()
    }
    route_ids = [name_to_id[city.casefold()] for city in route]
    plt.figure(figsize=(10, 7))
    drawn_roads = set()

    for source, connections in graph.items():
        for destination, distance in connections:
            road = tuple(sorted((source, destination)))
            if road not in drawn_roads:
                x_values = [
                    positions[source][0],
                    positions[destination][0]
                ]
                y_values = [
                    positions[source][1],
                    positions[destination][1]
                ]
                plt.plot(
                    x_values,
                    y_values,
                    color="gray",
                    linewidth=1.5,
                    zorder=1
                )
                midpoint_x = sum(x_values) / 2
                midpoint_y = sum(y_values) / 2
                plt.text(
                    midpoint_x,
                    midpoint_y,
                    f"{distance} km",
                    fontsize=8
                )
                drawn_roads.add(road)
    for index in range(len(route_ids) - 1):
        source = route_ids[index]
        destination = route_ids[index + 1]
        plt.plot(
            [positions[source][0], positions[destination][0]],
            [positions[source][1], positions[destination][1]],
            color="red",
            linewidth=3,
            zorder=2
        )
    for city_id, city_name in locations.items():
        x, y = positions[city_id]
        plt.scatter(
            x,
            y,
            color="skyblue",
            edgecolors="black",
            s=700,
            zorder=3
        )
        plt.text(
            x,
            y,
            city_name,
            ha="center",
            va="center",
            fontsize=9,
            fontweight="bold",
            zorder=4
        )
    plt.title("Smart Delivery Route Optimization")
    plt.axis("off")
    plt.tight_layout()
    plt.show()
