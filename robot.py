
from campus import ROOMS, NODES, EDGES, get_distance
from csp import check_classroom
from ucs import uniform_cost_search


# Build campus navigation graph
def build_graph():

    graph = {node: [] for node in NODES}

    for first, second in EDGES:

        distance = get_distance(first, second)

        graph[first].append((second, distance))
        graph[second].append((first, distance))

    return graph


# Simulate robot classroom inspection
def inspect_classrooms(students, need_projector, required_type):

    graph = build_graph()

    visited_rooms = []
    inspection_log = []
    selected_room = None
    total_distance = 0

    # Start robot at campus entrance
    current_position = "Entrance"

    for room_name, room in ROOMS.items():

        # Find route to the candidate classroom
        path, distance = uniform_cost_search(
            graph,
            current_position,
            room_name
        )

        if path is None:
            continue

        # Move robot to the classroom
        total_distance += distance
        current_position = room_name
        visited_rooms.append(room_name)

        # Inspect classroom constraints
        valid, reasons = check_classroom(
            room_name,
            room,
            students,
            need_projector,
            required_type
        )

        if valid:

            inspection_log.append({
                "room": room_name,
                "status": "Approved",
                "reason": "All requirements satisfied",
                "route": path,
                "distance": distance
            })

            selected_room = room_name
            break

        else:

            inspection_log.append({
                "room": room_name,
                "status": "Rejected",
                "reason": ", ".join(reasons),
                "route": path,
                "distance": distance
            })

            # Return robot to corridor junction
            return_point = path[-2]

            return_path, return_distance = uniform_cost_search(
                graph,
                current_position,
                return_point
            )

            if return_path:

                total_distance += return_distance
                current_position = return_point

    return {
        "selected_room": selected_room,
        "visited_rooms": visited_rooms,
        "inspection_log": inspection_log,
        "total_distance": round(total_distance, 2),
        "final_position": current_position
    }
