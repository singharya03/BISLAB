import random
import math

subjects = ["Math", "Science", "English", "Computer"]
weights = [5, 4, 3, 4]

population_size = 30
generations = 100
mutation_rate = 0.1
crossover_rate = 0.8
total_hours = 12

# Generate random chromosome
def create_chromosome():
    return [random.randint(0, 6) for i in range(4)]

# Gene expression
def gene_expression(chromosome):
    return chromosome

# Calculate fitness
def fitness(chromosome):
    benefit = 0

    for i in range(4):
        benefit += weights[i] * math.sqrt(chromosome[i])

    penalty = abs(sum(chromosome) - total_hours) * 10

    return benefit - penalty

# Selection
def selection(population):
    candidates = random.sample(population, 3)
    return max(candidates, key=fitness)

# Crossover
def crossover(p1, p2):
    if random.random() < crossover_rate:
        point = random.randint(1, 3)
        return p1[:point] + p2[point:]

    return p1[:]

# Mutation
def mutation(child):
    for i in range(4):
        if random.random() < mutation_rate:
            child[i] = random.randint(0, 6)

    return child

# Initialize population
population = [create_chromosome()
              for i in range(population_size)]

best = max(population, key=fitness)

# Main algorithm
for g in range(generations):

    new_population = [best[:]]

    while len(new_population) < population_size:

        p1 = selection(population)
        p2 = selection(population)

        child = crossover(p1, p2)
        child = mutation(child)

        new_population.append(child)

    population = new_population

    current_best = max(population, key=fitness)

    if fitness(current_best) > fitness(best):
        best = current_best[:]

# Display result
result = gene_expression(best)

print("STUDENT STUDY HOURS OPTIMIZATION")
print("--------------------------------")

for i in range(4):
    print(subjects[i], ":", result[i], "hours")

print("--------------------------------")
print("Total Study Hours:", sum(result))
print("Best Fitness:", round(fitness(best), 2))
print("Optimization Completed!")
