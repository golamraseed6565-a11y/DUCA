
import heapq
import math

# Calculate estimated distance to the goal
def heuristic(positions, current, goal):
    x1, y1 = positions[current]
    x2, y2 = positions[goal]

    return math.sqrt((x2-x1)**2 + (y2-y1)**2)


# Find the shortest path using A*
def a_star(graph, positions, start, goal):

    queue = [(0, start, [start], 0)]
    visited = set()

    while queue:

        priority, current, path, cost = heapq.heappop(queue)

        if current == goal:
            return path, cost

        if current in visited:
            continue

        visited.add(current)

        for neighbor, distance in graph[current]:

            if neighbor not in visited:

                new_cost = cost + distance

                estimate = new_cost + heuristic(
                    positions, neighbor, goal
                )

                heapq.heappush(
                    queue,
                    (estimate, neighbor, path + [neighbor], new_cost)
                )

    return None, float("inf")
