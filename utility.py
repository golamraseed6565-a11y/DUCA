
from campus import NODES, EDGES, get_distance
from ucs import uniform_cost_search


# Build campus graph
def build_graph():

    graph = {node: [] for node in NODES}

    for first, second in EDGES:

        distance = get_distance(first, second)

        graph[first].append((second, distance))
        graph[second].append((first, distance))

    return graph


# Calculate classroom utility score
def calculate_utility(distance, capacity, students):

    distance_score = 1 / (1 + distance)

    extra_capacity = capacity - students
    capacity_score = 1 / (1 + extra_capacity)

    utility = (0.6 * distance_score) + (0.4 * capacity_score)

    return round(utility, 4)


# Rank suitable classrooms
def rank_classrooms(rooms, suitable_rooms):

    graph = build_graph()
    rankings = []

    for room_name in suitable_rooms:

        path, distance = uniform_cost_search(
            graph, "Entrance", room_name
        )

        if path is not None:

            capacity = rooms[room_name]["capacity"]

            rankings.append({
                "room": room_name,
                "distance": distance,
                "capacity": capacity
            })

    return sorted(
        rankings,
        key=lambda item: item["distance"]
    )
