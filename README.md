Municipality Route Finder: Rosario, Northern Samar
Overview
The Municipality Route Finder is a Python-based console application that models selected locations in Rosario, Northern Samar, using an unweighted and undirected graph.
The application allows users to select a starting location and destination, then find a route using either Breadth-First Search (BFS) or Depth-First Search (DFS).
The system demonstrates how graph data structures and traversal algorithms can be applied to a simplified location-based route-finding system.
Key Features
Displays 15 available locations.
Accepts starting and destination locations.
Provides BFS and DFS route-searching options.
Displays the resulting route and number of connection segments.
Validates user input and handles invalid selections.
Handles disconnected locations.
Includes automated unit tests for verification.
Project Structure
The project consists of four Python files, each responsible for a specific part of the application.
Rosario_Location_System/
│
├── graph_data.py
├── algorithms.py
├── main.py
└── test_routes.py
File
Description
graph_data.py
Defines the locations, connections, and graph structure.
algorithms.py
Implements Breadth-First Search and Depth-First Search.
main.py
Handles user interaction, input validation, algorithm selection, and route display.
test_routes.py
Contains automated tests for graph connectivity and route-searching functions.
Graph Model and Assumptions
The application represents the selected areas of Rosario, Northern Samar, as a graph consisting of 15 nodes and 17 bidirectional edges.
Nodes (15 Total)
Barangays
Brgy. Guindaulan
Brgy. Kailingan
Brgy. Bantolinao
Brgy. Ligaya
Brgy. Jamoog
Brgy. Salhag
Town Center
Rosario Church Parish
Rosario Mini Park
Rosario Municipal Unit
Rosario National High School
Nature Spots
Salhag Noos Falls
Ligaya Binuga Hills
Jamoog Pungkay
Guindaulan Dalugdugun Hills
Guindaulan Bitay Falls
Edges (17 Connections)
Each edge represents a simplified road or trail connection between two locations.
Assumptions
Unweighted Edges: Every connection has a weight of 1, regardless of actual physical distance.
Undirected Graph: Connections are bidirectional, allowing movement between connected locations in either direction.
Simplified Network: The connections represent an assumed model and are not based on surveyed road measurements.
Connected Graph: All 15 locations belong to one connected network, allowing a route between any two locations.
Visual Connection Graph
The following Mermaid diagram illustrates the relationships between the 15 locations and their 17 connections.
Network Diagram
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
ASCII Topology Map
A simplified text-based representation of the location connections:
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
Note: The ASCII map is a simplified illustration. The Mermaid diagram and graph_data.py contain the actual connections used by the application.
Program Components and Implementation
1. graph_data.py – Graph Definition
This file contains the graph's location data and connections.
It defines three main variables:
LOCATIONS – stores the 15 location names.
CONNECTIONS – stores the 17 pairs of connected locations.
GRAPH – represents the network using an adjacency list.
Graph Construction:
GRAPH = {name: [] for name in LOCATIONS}

for a, b in CONNECTIONS:
    GRAPH[a].append(b)
    GRAPH[b].append(a)
The dictionary comprehension creates an empty neighbor list for every location. The loop then adds each connection to both locations' adjacency lists, creating an undirected graph.
2. algorithms.py – Route-Finding Algorithms
This file implements the two graph traversal algorithms used by the application.
Breadth-First Search (BFS)
BFS explores the graph level by level, visiting nearby locations before exploring locations farther away.
Implementation characteristics:
Uses a deque as a FIFO queue.
Uses a visited set to prevent repeated exploration.
Stores complete paths while searching.
Returns the route with the fewest edges in an unweighted graph.
Returns None if the destination cannot be reached.
Depth-First Search (DFS)
DFS explores one branch as deeply as possible before backtracking to explore another branch.
Implementation characteristics:
Uses a list as a LIFO stack.
Uses a visited set to prevent repeated exploration.
Stores complete paths while searching.
Returns a valid route when the destination is reached.
Does not guarantee the shortest route.
Returns None if the destination cannot be reached.
Both algorithms receive three parameters:
Parameter
Description
graph
The adjacency-list representation of the network.
start
The starting location.
goal
The destination location.
3. main.py – Main Application
This file manages the application's execution and user interaction.
Its main responsibilities include:
Importing the graph and searching algorithms.
Displaying the available locations.
Accepting the starting point and destination.
Validating location names using find_location().
Allowing the user to select BFS or DFS.
Executing the selected searching algorithm.
Displaying the resulting route and segment count.
Handling invalid inputs and unsuccessful searches.
The find_location() function performs a case-insensitive location lookup. It returns the matching location name or None if no match is found.
4. test_routes.py – Automated Testing
This file uses Python's built-in unittest framework to verify the application's functionality.
The test suite includes four test methods:
Test Method
Purpose
test_all_places_are_connected
Checks whether every location has at least one connection.
test_all_pairs_have_valid_routes
Verifies BFS and DFS routes for all 225 starting-point and destination combinations.
test_no_route_to_isolated_node
Checks whether both algorithms return None for a disconnected destination.
test_unknown_location
Verifies that an unknown location is not matched by find_location().
The isolated test node is added only to a temporary graph copy during testing. It is not included in the actual location network.
Program Execution Flow
The application follows this execution sequence:
Graph Initialization – graph_data.py defines the locations and constructs the adjacency list.
Algorithm Preparation – algorithms.py provides the BFS and DFS functions.
Application Startup – main.py displays the system title and available locations.
User Input – The user enters a starting location and destination.
Input Validation – The program checks whether both locations exist in the graph.
Algorithm Selection – The user chooses BFS or DFS.
Route Searching – The selected algorithm explores the graph and searches for a path.
Result Processing – The returned route is checked by the main program.
Output Display – The system displays the route and the number of connection segments, or an appropriate error message.
Automated Verification – test_routes.py can be executed separately to test the application's functionality.
Algorithms Comparison
Feature
BFS
DFS
Data Structure
Queue (deque)
Stack (list)
Processing Order
FIFO
LIFO
Search Method
Level-by-level exploration
Depth-first exploration
Shortest Route
Guaranteed in an unweighted graph
Not guaranteed
Result
Shortest route in number of edges
A valid route, if one exists
Sample Program Outputs
1. Successful Route Using BFS
Input:
Starting point: Rosario Municipal Unit
Destination: Brgy. Kailingan

Choose an algorithm:
  1. BFS
  2. DFS
> 1
Output:
Route found using BFS (2 segment(s)):
Rosario Municipal Unit -> Rosario Church Parish -> Brgy. Kailingan
2. Successful Route Using DFS
Input:
Starting point: Rosario Municipal Unit
Destination: Brgy. Kailingan

Choose an algorithm:
  1. BFS
  2. DFS
> 2
Output:
Route found using DFS (4 segment(s)):
Rosario Municipal Unit -> Rosario Church Parish -> Rosario Mini Park -> Rosario National High School -> Brgy. Kailingan
3. Route to a Nature Spot Using BFS
Input:
Starting point: Rosario Municipal Unit
Destination: Guindaulan Bitay Falls

Choose an algorithm:
  1. BFS
  2. DFS
> 1
Output:
Route found using BFS (5 segment(s)):
Rosario Municipal Unit -> Rosario Church Parish -> Brgy. Kailingan -> Brgy. Bantolinao -> Brgy. Guindaulan -> Guindaulan Bitay Falls
4. Invalid Location
Input:
Starting point: Rosario Municipal Unit
Destination: Unknown Location
Output:
[Error] Unknown location entered. Please select from the listed locations.
5. Invalid Algorithm Selection
Input:
Choose an algorithm:
  1. BFS
  2. DFS
> 3
Output:
[Error] Invalid algorithm choice.
6. No Route Exists
This scenario is verified through the isolated-node test in test_routes.py.
Expected algorithm result:
No route exists between Rosario Municipal Unit and Isolated Test Node.
Note: The normal application does not accept the isolated test node because it is not included in GRAPH. This scenario is tested directly through the searching functions.
Installation and Usage
Requirements
Python 3.8 or higher.
A Python-compatible code editor or terminal.
All four project files saved in the same directory.
Run the Application
Open the project directory.
Open a terminal in the project folder.
Execute:
python main.py
Enter the starting location and destination.
Select the desired searching algorithm.
View the resulting route.
Run the Automated Tests
Execute the following command from the project directory:
python -m unittest test_routes.py
This runs the four test methods and displays the test results.
Testing and Verification
The automated tests verify the following:
Every location has at least one connection.
BFS and DFS can find valid routes between all 225 location pairs.
Each returned route begins and ends at the requested locations.
Every consecutive pair of locations in a returned route has a valid graph connection.
BFS returns a route that is no longer than the DFS route for each tested pair.
Both algorithms return None when the destination is isolated.
Unknown locations are correctly rejected.
Expected Test Output:
....
----------------------------------------------------------------------
Ran 4 tests in 0.001s

OK
The four dots indicate that all four test methods passed successfully. The execution time may vary depending on the computer.
Limitations
The current implementation has the following limitations:
Connections are simplified and are not based on verified road measurements.
All edges have equal weight.
Actual travel distance and travel time are not calculated.
Traffic and road conditions are not considered.
Only locations included in the graph can be selected.
DFS does not guarantee the shortest route.
The application uses a console interface rather than a graphical map.
Future Improvements
Possible enhancements include:
Adding a graphical user interface.
Integrating a visual map of Rosario, Northern Samar.
Using actual road-distance data.
Implementing weighted edges for distance or travel time.
Adding Dijkstra's algorithm for weighted shortest-path searching.
Expanding the network with additional locations and connections.
Conclusion
The Municipality Route Finder demonstrates the application of graph data structures and traversal algorithms in a simplified location-based routing system.
Using 15 nodes and 17 bidirectional connections, the project represents selected barangays, town-center locations, and nature spots in Rosario, Northern Samar.
The implementation of BFS and DFS allows the application to explore the network and identify possible routes between selected locations. BFS finds the route with the fewest connection segments in the unweighted graph, while DFS explores connected locations using a depth-first approach.
Through its modular Python structure and automated tests, the project demonstrates how graph representation, algorithm implementation, user input validation, and software testing work together in developing a functional route-finding application.
