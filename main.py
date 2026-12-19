from algorithms import bfs_shortest_path, dfs_path
from graph_data import GRAPH


def find_location(graph, text):
    names = list(graph)
    text = text.strip()
    if text.isdecimal() and 1 <= int(text) <= len(names):
        return names[int(text) - 1]
    for name in names:
        if name.lower() == text.lower():
            return name
    return None


def ask_location(graph, prompt):
    while True:
        answer = input(prompt)
        location = find_location(graph, answer)
        if location:
            return location
        print("[Error] Unknown location entered. Please select from the listed locations.")


def main():
    graph = GRAPH
    algorithms = {"1": ("BFS", bfs_shortest_path), "2": ("DFS", dfs_path)}
    print("=== Rosario Route Finder ===")
    while True:
        print("\nAvailable locations:")
        for number, name in enumerate(graph, 1):
            print(f"{number:>3}. {name}")
        start = ask_location(graph, "Starting point: ")
        goal = ask_location(graph, "Destination: ")

        choice = ""
        while choice not in algorithms:
            choice = input("Choose an algorithm:\n  1. BFS\n  2. DFS\n> ").strip()

        label, search = algorithms[choice]
        route = search(graph, start, goal)
        if route:
            print(f"\nRoute found using {label} ({len(route) - 1} segment(s)):")
            print(" -> ".join(route))
        else:
            print(f"\nNo route exists between {start} and {goal}.")

        if input("\nSearch again? (y/n): ").strip().lower() != "y":
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
        
