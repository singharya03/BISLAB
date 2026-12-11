import random
import networkx as nx
import matplotlib.pyplot as plt

# 1. Create network
graph = {
    'R1': {'R2': 2, 'R4': 4},
    'R2': {'R1': 2, 'R3': 3, 'R5': 5},
    'R3': {'R2': 3, 'R6': 2},
    'R4': {'R1': 4, 'R5': 2},
    'R5': {'R4': 2, 'R2': 5, 'R6': 3},
    'R6': {'R3': 2, 'R5': 3}
}

# 2. Find all possible routes
def find_routes(node, destination, path=None):
    if path is None:
        path = []

    path = path + [node]

    if node == destination:
        return [path]

    routes = []

    for next_node in graph[node]:
        if next_node not in path:
            routes += find_routes(next_node, destination, path)

    return routes

# 3. Calculate route cost
def fitness(path):
    cost = 0

    for i in range(len(path) - 1):
        cost += graph[path[i]][path[i + 1]]

    return cost

# 4. Initialize GWO
random.seed(10)

routes = find_routes('R1', 'R6')

N = 10
iterations = 20

wolves = [random.choice(routes) for _ in range(N)]

best_route = None
best_cost = float('inf')
best_costs = []

# 5. GWO iterations
for t in range(iterations):

    wolves.sort(key=fitness)

    alpha = wolves[0]
    beta = wolves[1]
    delta = wolves[2]

    # Store best solution found so far
    if fitness(alpha) < best_cost:
        best_route = alpha.copy()
        best_cost = fitness(alpha)

    best_costs.append(best_cost)

    new_wolves = []

    for wolf in wolves:

        leader = random.choice([alpha, beta, delta])

        if random.random() < 0.8:
            new_wolves.append(leader.copy())
        else:
            new_wolves.append(random.choice(routes).copy())

    wolves = new_wolves

# Check final population
wolves.sort(key=fitness)

if fitness(wolves[0]) < best_cost:
    best_route = wolves[0].copy()
    best_cost = fitness(wolves[0])

best_costs.append(best_cost)

# 6. Display result
print("Optimal Route:", " -> ".join(best_route))
print("Minimum Route Cost:", best_cost)

# 7. Create network visualization
G = nx.Graph()

for node in graph:
    for neighbor, cost in graph[node].items():
        G.add_edge(node, neighbor, weight=cost)

pos = {
    'R1': (0, 1),
    'R2': (1, 2),
    'R3': (2, 2),
    'R4': (1, 0),
    'R5': (2, 0),
    'R6': (3, 1)
}

route_edges = list(zip(best_route, best_route[1:]))

plt.figure(figsize=(12, 5))

# First graph: Network topology
plt.subplot(1, 2, 1)

nx.draw(
    G, pos,
    with_labels=True,
    node_color='lightblue',
    node_size=1800,
    font_size=11
)

nx.draw_networkx_edges(
    G, pos,
    edgelist=route_edges,
    edge_color='red',
    width=3
)

nx.draw_networkx_edge_labels(
    G, pos,
    edge_labels=nx.get_edge_attributes(G, 'weight')
)

plt.title("Optimal Network Route")

# Second graph: Convergence graph
plt.subplot(1, 2, 2)

plt.plot(
    range(len(best_costs)),
    best_costs,
    marker='o'
)

plt.xlabel("Iterations")
plt.ylabel("Best Route Cost")
plt.title("GWO Convergence Graph")
plt.grid(True)

plt.tight_layout()
plt.show()
