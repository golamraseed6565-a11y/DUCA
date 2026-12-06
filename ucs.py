
import heapq

# Find the minimum-cost route
def uniform_cost_search(graph, start, goal):

    priority_queue = [(0, start, [start])]
    visited = set()

    while priority_queue:

        cost, current, path = heapq.heappop(priority_queue)

        if current == goal:
            return path, cost

        if current in visited:
            continue

        visited.add(current)

        # Explore connected locations
        for neighbor, distance in graph[current]:

            if neighbor not in visited:

                new_cost = cost + distance

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbor, path + [neighbor])
                )

    return None, float("inf")
