
from graph_data import GRAPH
from algorithms import bfs_shortest_path, dfs_path


def find_location(graph, search_name):
    for name in graph:
        if name.lower() == search_name.lower():
            return name
    return None


print("========== ROSARIO LOCATION SYSTEM ==========")

print("\nAVAILABLE LOCATIONS:")

for number, location in enumerate(GRAPH, start=1):
    print(f"{number}. {location}")

start_input = input("\nEnter starting location: ")
goal_input = input("Enter destination: ")

start = find_location(GRAPH, start_input)
goal = find_location(GRAPH, goal_input)

if start is None or goal is None:
    print("\nError: Location not found.")

else:
    print("\n========== ROUTE RESULTS ==========")

    bfs_result = bfs_shortest_path(GRAPH, start, goal)
    dfs_result = dfs_path(GRAPH, start, goal)

    print("\nBFS SHORTEST PATH:")

    if bfs_result:
        print(" -> ".join(bfs_result))
        print("Total Steps:", len(bfs_result) - 1)
    else:
        print("No route found.")

    print("\nDFS PATH:")

    if dfs_result:
        print(" -> ".join(dfs_result))
        print("Total Steps:", len(dfs_result) - 1)
    else:
        print("No route found.")
        
