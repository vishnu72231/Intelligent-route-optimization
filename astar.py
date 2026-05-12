import heapq

def heuristic(a, b):
    return abs(ord(a) - ord(b))

def astar(graph, start, goal):
    queue = [(0, start)]
    costs = {start: 0}

    while queue:
        _, current = heapq.heappop(queue)

        if current == goal:
            return costs[current]

        for neighbor, weight in graph[current].items():
            new_cost = costs[current] + weight

            if neighbor not in costs or new_cost < costs[neighbor]:
                costs[neighbor] = new_cost
                priority = new_cost + heuristic(neighbor, goal)
                heapq.heappush(queue, (priority, neighbor))

    return costs[goal]
