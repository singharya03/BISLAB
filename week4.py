
import random
import math

# Objective function
def fitness(x):
    return x ** 2

# Parameters
n = 10
Pa = 0.25
iterations = 50

# Generate random nests
nests = [random.uniform(-10, 10) for i in range(n)]

# Find best nest
best = min(nests, key=fitness)

# Cuckoo Search
for iteration in range(iterations):

    for i in range(n):

        # Generate new solution using Levy flight
        step = random.gauss(0, 1)
        new_nest = nests[i] + step * 0.5

        # Select a random nest
        j = random.randint(0, n - 1)

        # Replace if new solution is better
        if fitness(new_nest) < fitness(nests[j]):
            nests[j] = new_nest

    # Sort nests
    nests.sort(key=fitness)

    # Abandon worst nests
    for i in range(n):
        if random.random() < Pa:
            nests[i] = random.uniform(-10, 10)

    # Update best nest
    current_best = min(nests, key=fitness)

    if fitness(current_best) < fitness(best):
        best = current_best

# Display result
print("CUCKOO SEARCH OPTIMIZATION")
print("--------------------------")
print("Best Solution:", round(best, 4))
print("Minimum Fitness:", round(fitness(best), 6))
print("Optimization Completed!")


