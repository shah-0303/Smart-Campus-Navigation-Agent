import networkx as nx
import matplotlib.pyplot as plt
from queue import Queue
import heapq

# ---------------------------------
# CAMPUS GRAPH REPRESENTATION
# ---------------------------------

campus = {
    "Main Gate": {
        "Administration Block": 150,
        "Cafeteria": 100,
        "Laboratory": 180
    },

    "Administration Block": {
        "Main Gate": 150,
        "Library": 120,
        "Classroom": 200,
        "Cafeteria": 80
    },

    "Library": {
        "Administration Block": 120,
        "Classroom": 100
    },

    "Cafeteria": {
        "Main Gate": 100,
        "Administration Block": 80,
        "Classroom": 90,
        "Laboratory": 70
    },

    "Classroom": {
        "Administration Block": 200,
        "Library": 100,
        "Cafeteria": 90,
        "Laboratory": 130
    },

    "Laboratory": {
        "Main Gate": 180,
        "Cafeteria": 70,
        "Classroom": 130
    }
}

# ---------------------------------
# AGENT KNOWLEDGE
# ---------------------------------

visited_locations = []
blocked_paths = []

# Example blocked path
# blocked_paths = [("Administration Block", "Library")]


# ---------------------------------
# BFS SEARCH
# ---------------------------------

def bfs(graph, start, goal):

    queue = Queue()
    queue.put((start, [start]))

    visited = set()

    while not queue.empty():

        current, path = queue.get()

        if current == goal:
            return path

        if current not in visited:
            visited.add(current)

            for neighbor in graph[current]:

                if (current, neighbor) not in blocked_paths and \
                   (neighbor, current) not in blocked_paths:

                    queue.put(
                        (neighbor, path + [neighbor])
                    )

    return None


# ---------------------------------
# DFS SEARCH
# ---------------------------------

def dfs(graph, start, goal, path=None):

    if path is None:
        path = []

    path = path + [start]

    if start == goal:
        return path

    for neighbor in graph[start]:

        if neighbor not in path:

            if (start, neighbor) not in blocked_paths and \
               (neighbor, start) not in blocked_paths:

                result = dfs(
                    graph,
                    neighbor,
                    goal,
                    path
                )

                if result:
                    return result

    return None


# ---------------------------------
# A* SEARCH
# ---------------------------------

def heuristic(node, goal):
    return 1


def a_star(graph, start, goal):

    priority_queue = []
    heapq.heappush(priority_queue, (0, start, [start]))

    visited = set()

    while priority_queue:

        cost, current, path = heapq.heappop(priority_queue)

        if current == goal:
            return path

        if current not in visited:
            visited.add(current)

            for neighbor, weight in graph[current].items():

                if (current, neighbor) not in blocked_paths and \
                   (neighbor, current) not in blocked_paths:

                    total_cost = (
                        cost +
                        weight +
                        heuristic(neighbor, goal)
                    )

                    heapq.heappush(
                        priority_queue,
                        (
                            total_cost,
                            neighbor,
                            path + [neighbor]
                        )
                    )

    return None


# ---------------------------------
# PATH COST CALCULATION
# ---------------------------------

def calculate_cost(graph, path):

    total_cost = 0

    for i in range(len(path) - 1):
        total_cost += graph[path[i]][path[i+1]]

    return total_cost


# ---------------------------------
# GRAPH VISUALIZATION
# ---------------------------------

def draw_graph(path=None):

    G = nx.Graph()

    for node in campus:
        for neighbor, weight in campus[node].items():
            G.add_edge(node, neighbor, weight=weight)

    pos = {
        "Main Gate": (-2, -2),
        "Administration Block": (-2, 1),
        "Library": (0, 2),
        "Cafeteria": (0, -0.5),
        "Classroom": (2, 1),
        "Laboratory": (2, -2)
    }

    node_colors = [
        "red",
        "green",
        "skyblue",
        "orange",
        "violet",
        "cyan"
    ]

    plt.figure(figsize=(12, 8))

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=4000,
        node_color=node_colors,
        font_weight="bold"
    )

    edge_labels = nx.get_edge_attributes(
        G,
        'weight'
    )

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=edge_labels
    )

    # Highlight selected path
    if path:

        path_edges = list(
            zip(path, path[1:])
        )

        nx.draw_networkx_edges(
            G,
            pos,
            edgelist=path_edges,
            width=5,
            edge_color='blue'
        )

    plt.title(
        "Smart Campus Navigation Agent"
    )

    plt.savefig("Graph.png")
    plt.show()


# ---------------------------------
# MAIN PROGRAM
# ---------------------------------

print("\n========== SMART CAMPUS NAVIGATION ==========\n")

print("Available Destinations:")
for location in campus.keys():
    if location != "Main Gate":
        print("-", location)

destination = input(
    "\nEnter Destination: "
)

algorithm = input(
    "\nChoose Algorithm (BFS / DFS / A*): "
).upper()

start = "Main Gate"

if algorithm == "BFS":
    path = bfs(campus, start, destination)

elif algorithm == "DFS":
    path = dfs(campus, start, destination)

elif algorithm == "A*":
    path = a_star(campus, start, destination)

else:
    print("Invalid Algorithm!")
    exit()

# Output Result
if path:

    cost = calculate_cost(
        campus,
        path
    )

    print("\n===== ROUTE FOUND =====")
    print("Selected Path:")

    print(" -> ".join(path))

    print("\nTravel Cost:", cost)

    visited_locations.extend(path)

    print("\nVisited Locations:")
    print(visited_locations)

    draw_graph(path)

else:
    print("\nNo Path Found!")