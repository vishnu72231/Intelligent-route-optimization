from dijkstra import dijkstra
from astar import astar

graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}

start = 'A'
goal = 'D'

print("Dijkstra Shortest Distance:", dijkstra(graph, start, goal))
print("A* Shortest Distance:", astar(graph, start, goal))
