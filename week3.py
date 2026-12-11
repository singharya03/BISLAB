import random

# Distance matrix between 4 cities
D = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

n = len(D)

# ACO parameters
ants = 10
iterations = 50
alpha = 1
beta = 2
rho = 0.5
Q = 100

# Initialize pheromone matrix
pheromone = [[1 for j in range(n)] for i in range(n)]

best_route = None
best_distance = float('inf')

for iteration in range(iterations):

    all_routes = []
    
    for ant in range(ants):

        start = random.randint(0, n - 1)
        route = [start]
        visited = [start]

        while len(visited) < n:

            current = route[-1]
            probabilities = []

            for city in range(n):
                if city not in visited:
                    eta = 1 / D[current][city]
                    p = (pheromone[current][city] ** alpha) * (eta ** beta)
                    probabilities.append((city, p))

            total = sum(p for city, p in probabilities)
            probabilities = [(city, p / total) for city, p in probabilities]

            # Select next city using probabilities
            r = random.random()
            cumulative = 0

            for city, p in probabilities:
                cumulative += p
                if r <= cumulative:
                    next_city = city
                    break

            route.append(next_city)
            visited.append(next_city)

        # Return to starting city
        route.append(start)

        # Calculate total distance
        distance = 0
        for i in range(len(route) - 1):
            distance += D[route[i]][route[i + 1]]

        all_routes.append((route, distance))

        if distance < best_distance:
            best_distance = distance
            best_route = route[:]

    # Pheromone evaporation
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)

    # Pheromone deposit
    for route, distance in all_routes:
        deposit = Q / distance

        for i in range(len(route) - 1):
            a = route[i]
            b = route[i + 1]
            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

# Display result
print("ANT COLONY OPTIMIZATION")
print("-----------------------")
print("Best Route:", " -> ".join(str(city) for city in best_route))
print("Shortest Distance:", best_distance)
print("Optimization Completed!")

