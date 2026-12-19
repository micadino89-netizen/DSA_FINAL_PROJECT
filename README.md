# Municipality Route Finder: Rosario, Northern Samar

## 1. Project Overview

The Municipality Route Finder is a Python console application that uses a graph to represent selected locations in Rosario, Northern Samar.

Its main purpose is to find a possible route between two selected locations using two graph traversal algorithms: **Breadth-First Search (BFS)** and **Depth-First Search (DFS)**.

The user chooses a starting location, enters a destination, and selects which algorithm to use. After searching, the program displays the route and the total number of connection segments.

### Main Features

- Displays 15 numbered locations.
- Asks for a starting point and a destination (capital letters do not matter).
- Provides two searching algorithms: BFS and DFS.
- Lets the user choose which algorithm to run.
- Displays the route in order, from the starting point to the destination.
- Counts the number of connection segments.
- Handles unknown locations and invalid algorithm choices with an error message.
- Handles the case where no route exists.
- Includes automated tests.

---

## 2. Project File Structure

The project is divided into four Python files. Each file has its own responsibility, and all of them work together to find a route.

```text
Rosario_Location_System/
├── graph_data.py
├── algorithms.py
├── main.py
└── test_routes.py
```

| File | Purpose |
|---|---|
| `graph_data.py` | Stores the locations and connections and creates the graph. |
| `algorithms.py` | Contains the BFS and DFS searching algorithms. |
| `main.py` | Handles user input, validation, algorithm selection, and output. |
| `test_routes.py` | Tests the graph and the searching algorithms. |

---

## 3. Graph Model and Assumptions

The project uses a graph to represent selected locations in Rosario, Northern Samar. A graph has two main parts:

- **Nodes (vertices):** the locations.
- **Edges:** the connections between locations.

The graph contains **15 nodes** and **17 bidirectional connections**.

### 3.1 Nodes (15 Total)

**Barangays**

1. Brgy. Guindaulan
2. Brgy. Kailingan
3. Brgy. Bantolinao
4. Brgy. Ligaya
5. Brgy. Jamoog
6. Brgy. Salhag

**Town Center**

7. Rosario Church Parish
8. Rosario Mini Park
9. Rosario Municipal Unit
10. Rosario National High School

**Nature Spots**

11. Salhag Noos Falls
12. Ligaya Binuga Hills
13. Jamoog Pungkay
14. Guindaulan Dalugdugun Hills
15. Guindaulan Bitay Falls

### 3.2 Edges (17 Connections)

The edges represent simplified roads or trails connecting two locations. Because the graph is undirected, each connection works in both directions.

For example, the connection `("Rosario Municipal Unit", "Rosario Church Parish")` means that Rosario Municipal Unit is connected to Rosario Church Parish, and Rosario Church Parish is also connected to Rosario Municipal Unit.

### 3.3 Graph Assumptions

1. **Unweighted graph:** every connection counts as 1. Physical distance is not considered.
2. **Undirected graph:** every connection can be followed in both directions.
3. **Simplified map:** the connections are assumptions for this project, not surveyed road measurements.
4. **Connected network:** all 15 locations are connected, so a route exists between any two locations.

---

## 4. Visual Connection Graph

The following diagrams show the connections between all locations.

### 4.1 Interactive Network Diagram (Mermaid)

```mermaid
graph TD
    N0["Brgy. Guindaulan"]
    N1["Brgy. Kailingan"]
    N2["Brgy. Bantolinao"]
    N3["Brgy. Ligaya"]
    N4["Brgy. Jamoog"]
    N5["Brgy. Salhag"]
    N6["Rosario Church Parish"]
    N7["Rosario Mini Park"]
    N8["Rosario Municipal Unit"]
    N9["Salhag Noos Falls"]
    N10["Ligaya Binuga Hills"]
    N11["Jamoog Pungkay"]
    N12["Guindaulan Dalugdugun Hills"]
    N13["Guindaulan Bitay Falls"]
    N14["Rosario National High School"]

    N8 --- N6
    N8 --- N3
    N6 --- N7
    N6 --- N1
    N7 --- N14
    N7 --- N3
    N3 --- N10
    N3 --- N4
    N4 --- N11
    N4 --- N5
    N5 --- N9
    N14 --- N1
    N1 --- N2
    N2 --- N0
    N0 --- N12
    N0 --- N13
    N10 --- N11
```

### 4.2 ASCII Topology Map (Plain-Text View)

Names are shortened to fit.

```text
[Jamoog Pungkay]=========[Ligaya Binuga Hills]
   |                        |
[Brgy. Jamoog]===========[Brgy. Ligaya]===========[Mini Park]==============[National High School]
   |                        |                        |                        |
[Brgy. Salhag]           [Municipal Unit]=========[Church Parish]==========[Brgy. Kailingan]
   |                                                                          |
[Salhag Noos Falls]                                                        [Brgy. Bantolinao]
                                                                              |
                                                  [Bitay Falls]============[Brgy. Guindaulan]
                                                                              |
                                                                           [Dalugdugun Hills]
```

> **Note:** the ASCII map is a simplified illustration. The Mermaid diagram and the connections in `graph_data.py` define the actual graph.

---

## 5. How to Run

1. Make sure Python 3.8 or newer is installed.
2. Put the four files in the same folder and open that folder in a terminal.
3. Run the program:

```bash
python main.py
```

4. Run the automated tests:

```bash
python -m unittest test_routes -v
```

> If `test_routes.py` is inside a folder named `tests`, use `python -m unittest discover tests -v` instead.

---

## 6. Program Structure and Code Explanation

### 6.1 `graph_data.py`: Graph Creation

This file holds the locations and their connections. It has three variables.

**`LOCATIONS`** is a list with the names of all 15 locations. Each name is one node of the graph.

```python
LOCATIONS = [
    "Brgy. Guindaulan",
    "Brgy. Kailingan",
    "Brgy. Bantolinao",
    "Brgy. Ligaya",
    "Brgy. Jamoog",
    "Brgy. Salhag",
    "Rosario Church Parish",
    "Rosario Mini Park",
    "Rosario Municipal Unit",
    "Salhag Noos Falls",
    "Ligaya Binuga Hills",
    "Jamoog Pungkay",
    "Guindaulan Dalugdugun Hills",
    "Guindaulan Bitay Falls",
    "Rosario National High School",
]
```

**`CONNECTIONS`** is a list of the 17 connections. Each tuple holds two connected locations.

```python
CONNECTIONS = [
    ("Rosario Municipal Unit", "Rosario Church Parish"),
    ("Rosario Municipal Unit", "Brgy. Ligaya"),
    ("Rosario Church Parish", "Rosario Mini Park"),
    ("Rosario Church Parish", "Brgy. Kailingan"),
    ("Rosario Mini Park", "Rosario National High School"),
    ("Rosario Mini Park", "Brgy. Ligaya"),
    ("Brgy. Ligaya", "Ligaya Binuga Hills"),
    ("Brgy. Ligaya", "Brgy. Jamoog"),
    ("Brgy. Jamoog", "Jamoog Pungkay"),
    ("Brgy. Jamoog", "Brgy. Salhag"),
    ("Brgy. Salhag", "Salhag Noos Falls"),
    ("Rosario National High School", "Brgy. Kailingan"),
    ("Brgy. Kailingan", "Brgy. Bantolinao"),
    ("Brgy. Bantolinao", "Brgy. Guindaulan"),
    ("Brgy. Guindaulan", "Guindaulan Dalugdugun Hills"),
    ("Brgy. Guindaulan", "Guindaulan Bitay Falls"),
    ("Ligaya Binuga Hills", "Jamoog Pungkay"),
]
```

**`GRAPH`** is a dictionary that turns those pairs into an adjacency list: each location points to the list of locations connected to it.

```python
GRAPH = {name: [] for name in LOCATIONS}

for a, b in CONNECTIONS:
    GRAPH[a].append(b)
    GRAPH[b].append(a)
  
```

| Line | What it does |
|---|---|
| `GRAPH = {name: [] for name in LOCATIONS}` | Makes a dictionary where every location is a key with an empty list of neighbors. |
| `for a, b in CONNECTIONS:` | Reads each connection one by one. |
| `GRAPH[a].append(b)` | Adds `b` to the neighbors of `a`. |
| `GRAPH[b].append(a)` | Adds `a` to the neighbors of `b`, so the connection works in both directions. |

For example, the connection `("Rosario Municipal Unit", "Rosario Church Parish")` is stored like this:

```text
Rosario Municipal Unit: Rosario Church Parish
Rosario Church Parish: Rosario Municipal Unit
```

### 6.2 `algorithms.py`: Pathfinding Algorithms

This file contains the two searching algorithms. Both take a `graph`, a `start` location and a `goal` location. Both return the route as a list of locations, or `None` if there is no route.

#### Breadth-First Search (BFS)

BFS searches the graph level by level. It checks nearby locations first before moving farther away. It uses a queue, which follows the **FIFO** rule (First In, First Out): the first path added is the first one removed.

```python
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
```

| Line | What it does |
|---|---|
| `from collections import deque` | Imports a double-ended queue that removes items from the front quickly. |
| `queue = deque([[start]])` | The queue holds whole routes. It starts with one route that contains only the start. |
| `visited = {start}` | A set of locations already reached, so the search never loops. |
| `while queue:` | Keeps going while there are routes left to extend. |
| `path = queue.popleft()` | Takes the oldest route from the front of the queue. |
| `if path[-1] == goal:` | `path[-1]` is the last location of the route. If it is the goal, the route is complete. |
| `return path` | Returns the finished route. |
| `for neighbor in graph[path[-1]]:` | Looks at every location connected to the end of the route. |
| `if neighbor not in visited:` | Skips locations that were already reached. |
| `visited.add(neighbor)` | Marks the location as reached. |
| `queue.append(path + [neighbor])` | Adds a longer route ending at that neighbor to the back of the queue. |
| `return None` | The queue ran out without reaching the goal, so no route exists. |

**Why BFS finds the shortest route:** the graph is unweighted, and the queue checks all routes with 1 segment first, then 2, then 3, and so on. The first route that reaches the goal has the fewest connection segments.

#### Depth-First Search (DFS)

DFS follows one branch as deep as possible before going back to try another. It uses a stack, which follows the **LIFO** rule (Last In, First Out): the newest path is the first one removed.

```python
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
    
```

| Line | What it does |
|---|---|
| `stack = [[start]]` | A list used as a stack. It starts with one route that contains only the start. |
| `visited = set()` | An empty set of locations already explored. |
| `while stack:` | Keeps going while there are routes left to try. |
| `path = stack.pop()` | Takes the newest route from the end of the stack. |
| `node = path[-1]` | The last location of that route. |
| `if node == goal:` / `return path` | If the route reached the goal, return it. |
| `if node not in visited:` | Only explores a location the first time it is reached. |
| `visited.add(node)` | Marks the location as explored. |
| `for neighbor in reversed(graph[node]):` | Goes through neighbors in reverse, so the first listed neighbor is pushed last and explored first. |
| `stack.append(path + [neighbor])` | Pushes a longer route ending at that neighbor. |
| `return None` | The stack ran out, so no route exists. |

**Important difference:** DFS finds a valid route, but not always the shortest one. The result depends on the order in which neighbors are explored.

#### BFS and DFS Compared

| | BFS | DFS |
|---|---|---|
| Data structure | Queue (first in, first out) | Stack (last in, first out) |
| Search order | Level by level | One branch as deep as possible |
| Route found | Fewest segments | Any valid route |

### 6.3 `main.py`: Main Program and User Interface

This file connects the graph and the algorithms to the user. It handles input, validation, algorithm selection, and output.

#### Imports

```python
from graph_data import GRAPH
from algorithms import bfs_shortest_path, dfs_path
```

These lines bring in the graph and the two search functions.

#### `find_location(graph, search_name)`

```python
def find_location(graph, search_name):
    for name in graph:
        if name.lower() == search_name.lower():
            return name
    return None
```

| Line | What it does |
|---|---|
| `for name in graph:` | Checks each location in the graph. |
| `if name.lower() == search_name.lower():` | Compares the typed text with the location name, ignoring capital letters. |
| `return name` | Returns the real location name when it matches. |
| `return None` | Nothing matched, so the location is unknown. |

For example, typing `brgy. ligaya` still matches `Brgy. Ligaya`.

#### `main()`

```python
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
```

| Part | What it does |
|---|---|
| `print("========== ROSARIO LOCATION SYSTEM ==========")` | Displays the program title. |
| `for number, location in enumerate(GRAPH, start=1):` | Prints the numbered list of all 15 locations. `start=1` makes the numbering begin at 1. |
| `input("\nStarting point: ").strip()` | Reads the starting location. `strip()` removes extra spaces at the beginning and end. |
| `input("Destination: ").strip()` | Reads the destination the same way. |
| `start = find_location(...)` / `goal = find_location(...)` | Checks that both places exist in the graph. |
| `if start is None or goal is None:` | If either place is unknown, the program prints an error message and `return` stops `main()`. |
| `choice = input("> ").strip()` | Reads the algorithm choice: `1` for BFS or `2` for DFS. |
| `if choice == "1":` / `elif choice == "2":` | Runs `bfs_shortest_path` or `dfs_path` and saves the result in `route`. |
| `else:` | Any other choice prints `[Error] Invalid algorithm choice.` and stops. |
| `if route:` | A route was found. Prints the algorithm used, the segment count (`len(route) - 1`), and the route joined with ` -> `. |
| `else:` | No route was found. Prints `No route exists between <start> and <goal>.` |

#### Starting the program

```python
if __name__ == "__main__":
    main()
```

`main()` only runs when the file is run directly. It does not run when another file imports `main.py`. The tests rely on this, because `test_routes.py` imports `find_location` from `main.py`.

### 6.4 `test_routes.py`: Testing and Verification

This file checks that the graph and the algorithms work. It uses Python's built-in `unittest` module.

**`setUp`** prepares a separate copy of the graph for each test and adds an isolated test node with no connections. The original graph is not changed.

```python
def setUp(self):
    self.graph = {
        name: list(neighbors)
        for name, neighbors in GRAPH.items()
    }
    self.graph[ISOLATED] = []
```

| Test | What it checks |
|---|---|
| `test_all_places_are_connected` | Every one of the 15 locations has at least one neighbor. |
| `test_all_pairs_have_valid_routes` | For all 15 × 15 = 225 start and destination pairs, both BFS and DFS return a route that starts and ends correctly and uses only real connections. BFS is never longer than DFS. |
| `test_no_route_to_isolated_node` | BFS and DFS both return `None` when the destination is the isolated test node. |
| `test_unknown_location` | `find_location` returns `None` for a place that is not in the graph, such as `"Manila"`. |

The real map is fully connected, so the isolated test node is how the "No route exists" case is tested.

---

## 7. Detailed Process of Program Execution

```text
Start
  |
  v
Load the graph (graph_data.py)
  |
  v
Show the numbered list of locations
  |
  v
Ask for the starting point and the destination
  |
  v
Both locations known?  --- NO ---> print [Error] Unknown location ---> End
  |
 YES
  |
  v
Choose an algorithm: 1. BFS  2. DFS
  |
  v
Valid choice?  --- NO ---> print [Error] Invalid algorithm choice ---> End
  |
 YES
  |
  v
Run BFS (queue) or DFS (stack)
  |
  v
Route found?  --- YES ---> print the route and the segment count
  |                                      |
  NO                                     v
  |                                     End
  v
print "No route exists"
  |
  v
End
```

**Step 1: Load the graph.** `main.py` imports the graph from `graph_data.py`. It holds all 15 locations and their connections.

**Step 2: Start the application.** The `main()` function runs and displays the title:

```text
========== ROSARIO LOCATION SYSTEM ==========
```

**Step 3: Display the locations.** The `for` loop prints all 15 locations with their numbers.

**Step 4: Enter the starting point.** The user types the location where the route will begin.

```text
Starting point: Rosario Municipal Unit
```

**Step 5: Enter the destination.** The user types the location they want to reach.

```text
Destination: Brgy. Kailingan
```

**Step 6: Validate the locations.** `find_location()` checks both entries. If both exist, the program continues. If one or both do not exist, it prints `[Error] Unknown location entered. Please select from the listed locations.` and stops.

**Step 7: Select the algorithm.** The program displays the menu, and the user types 1 or 2.

```text
Choose an algorithm:
  1. BFS
  2. DFS
```

**Step 8: Search for the route.** The chosen algorithm explores the graph. BFS checks nearby locations first. DFS follows one branch before trying another.

**Step 9: Return the result.** The function returns either a list with the route or `None`.

**Step 10: Display the output.** If a route is found, the program prints the algorithm used, the number of segments, and the route. If not, it prints the no-route message.

---

## 8. Understanding BFS and DFS Through an Example

Suppose the user enters:

```text
Starting point: Rosario Municipal Unit
Destination: Brgy. Kailingan
```

### Using BFS

BFS checks locations in the order they were added to the queue.

| Order | Location checked | Added to the queue |
|---|---|---|
| 1 | Rosario Municipal Unit | Rosario Church Parish, Brgy. Ligaya |
| 2 | Rosario Church Parish | Rosario Mini Park, Brgy. Kailingan |
| 3 | Brgy. Ligaya | Ligaya Binuga Hills, Brgy. Jamoog |
| 4 | Rosario Mini Park | Rosario National High School |
| 5 | Brgy. Kailingan | Destination reached |

```text
Route found using BFS (2 segment(s)):
Rosario Municipal Unit 
