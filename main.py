from graph_data import GRAPH
from algorithms import bfs_shortest_path, dfs_path


def find_location(graph, search_name):
    for name in graph:
        if name.lower() == search_name.lower():
            return name
    return None


def main():
    print("========== ROSARIO LOCATION SYSTEM ==========")

    print("\nAVAILABLE LOCATIONS:")

    for number, location in enumerate(GRAPH, start=1):
        print(f"{number}. {location}")

    start_input = input("\nStarting point: ").strip()
    goal_input = input("Destination: ").strip()

    start = find_location(GRAPH, start_input)
    goal = find_location(GRAPH, goal_input)

    if start is None or goal is None:
        print("[Error] Unknown location entered. Please select from the listed locations.")
        return

    print("\nChoose an algorithm:")
    print("  1. BFS")
    print("  2. DFS")

    choice = input("> ").strip()

    if choice == "1":
        route = bfs_shortest_path(GRAPH, start, goal)
        algorithm = "BFS"

    elif choice == "2":
        route = dfs_path(GRAPH, start, goal)
        algorithm = "DFS"

    else:
        print("[Error] Invalid algorithm choice.")
        return

    if route:
        print(f"\nRoute found using {algorithm} ({len(route) - 1} segment(s)):")
        print(" -> ".join(route))
    else:
        print(f"\nNo route exists between {start} and {goal}.")


if __name__ == "__main__":
    main()
    
