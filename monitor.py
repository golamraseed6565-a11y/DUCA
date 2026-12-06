
# Prepare live robot monitoring information
def get_monitor_data(result, active_algorithm="UCS"):

    selected_room = result["selected_room"]

    if selected_room:
        robot_status = "Classroom Allocated"
    else:
        robot_status = "Searching - No Room Allocated"

    return {
        "algorithm": active_algorithm,
        "robot_status": robot_status,
        "selected_room": selected_room,
        "visited_rooms": result["visited_rooms"],
        "total_distance": result["total_distance"],
        "final_position": result["final_position"],
        "inspection_log": result["inspection_log"]
    }


# Display inspection decisions
def display_decisions(data):

    for item in data["inspection_log"]:

        print("\nClassroom:", item["room"])
        print("Status:", item["status"])
        print("Reason:", item["reason"])
        print("Route:", " -> ".join(item["route"]))
