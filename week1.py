import random

doctors = ["D1", "D2", "D3", "D4", "D5", "D6"]
shifts = ["M", "E", "N"]

population_size = 20
generations = 100
mutation_rate = 0.1

# Generate a random duty roster
def create_chromosome():
    return [random.choice(shifts) for i in range(6)]

# Calculate fitness
def fitness(chromosome):
    m = chromosome.count("M")
    e = chromosome.count("E")
    n = chromosome.count("N")

    penalty = abs(m - 2) + abs(e - 2) + abs(n - 2)

    return 1 / (1 + penalty)

# Selection
def selection(population):
    a = random.choice(population)
    b = random.choice(population)

    if fitness(a) > fitness(b):
        return a
    return b

# Crossover
def crossover(parent1, parent2):
    point = random.randint(1, 5)
    child = parent1[:point] + parent2[point:]
    return child

# Mutation
def mutation(child):
    if random.random() < mutation_rate:
        position = random.randint(0, 5)
        child[position] = random.choice(shifts)
    return child

# Initial population
population = [create_chromosome() for i in range(population_size)]

# Genetic Algorithm
for generation in range(generations):

    new_population = []

    while len(new_population) < population_size:
        parent1 = selection(population)
        parent2 = selection(population)

        child = crossover(parent1, parent2)
        child = mutation(child)

        new_population.append(child)

    population = new_population

# Find best solution
best = max(population, key=fitness)

# Display result
print("DOCTOR DUTY ROSTER OPTIMIZATION")
print("--------------------------------")

for shift in shifts:
    assigned = [
        doctors[i] for i in range(6)
        if best[i] == shift
    ]
    print(shift, "Shift:", assigned)

print("--------------------------------")

m = best.count("M")
e = best.count("E")
n = best.count("N")

penalty = abs(m - 2) + abs(e - 2) + abs(n - 2)

print("Best Chromosome:", best)
print("Penalty:", penalty)
print("Fitness:", round(fitness(best), 2))
print("Optimization Completed!")


