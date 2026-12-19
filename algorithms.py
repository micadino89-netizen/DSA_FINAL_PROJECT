
from collections import deque


def bfs_shortest_path(graph, start, goal):
    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()

        if path[-1] == goal:
            return path

        for neighbor in graph[path[-1]]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None


def dfs_path(graph, start, goal):
    stack = [[start]]
    visited = set()

    while stack:
        path = stack.pop()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(path + [neighbor])

    return None


print("\n========== ROSARIO LOCATION GRAPH ==========")

for location in GRAPH:
    print(location)
    for neighbor in GRAPH[location]:
        print("   ->", neighbor)
    print()

start = "Rosario Municipal Unit"
goal = "Salhag Noos Falls"

bfs_result = bfs_shortest_path(GRAPH, start, goal)
dfs_result = dfs_path(GRAPH, start, goal)

print("\n========== PATHFINDING RESULTS ==========")
print("Starting Location:", start)
print("Destination:", goal)

print("\nBFS SHORTEST PATH:")
if bfs_result:
    print(" -> ".join(bfs_result))
    print("Total Steps:", len(bfs_result) - 1)
else:
    print("No path found.")

print("\nDFS PATH:")
if dfs_result:
    print(" -> ".join(dfs_result))
    print("Total Steps:", len(dfs_result) - 1)
else:
    print("No path found.")
    
