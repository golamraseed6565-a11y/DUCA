
# Explore classrooms using DFS with backtracking
def dfs_rooms(graph, start, rooms, students, need_projector):

    visited = set()
    decisions = []

    def explore(current):

        visited.add(current)

        # Check if current location is a classroom
        if current in rooms:

            room = rooms[current]

            # Check classroom constraints
            if not room["available"]:
                decisions.append((current, "Rejected: Unavailable"))

            elif room["capacity"] < students:
                decisions.append((current, "Rejected: Insufficient capacity"))

            elif need_projector and not room["projector"]:
                decisions.append((current, "Rejected: Projector unavailable"))

            else:
                decisions.append((current, "Suitable classroom found"))
                return current

        # Explore connected locations
        for neighbor, distance in graph[current]:

            if neighbor not in visited:

                result = explore(neighbor)

                if result:
                    return result

        # Backtrack when no suitable room is found
        return None

    result = explore(start)

    return result, decisions, visited
