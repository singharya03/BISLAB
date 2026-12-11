import random

# Subjects and their teachers
subjects = ["Math", "English", "Science", "Computer"]

teachers_A = {
    "Math": "T1",
    "English": "T2",
    "Science": "T3",
    "Computer": "T4"
}

teachers_B = {
    "Math": "T2",
    "English": "T3",
    "Science": "T1",
    "Computer": "T4"
}

# Parameters
grid_size = 5
iterations = 100

# Calculate timetable conflicts
def fitness(cell):
    class_A, class_B = cell
    conflicts = 0

    for i in range(4):
        if teachers_A[class_A[i]] == teachers_B[class_B[i]]:
            conflicts += 1

    return conflicts

# Generate a random timetable
def create_cell():
    return (
        random.sample(subjects, 4),
        random.sample(subjects, 4)
    )

# Change two randomly selected periods
def mutate(cell):
    a = cell[0].copy()
    b = cell[1].copy()

    target = random.choice([a, b])
    i, j = random.sample(range(4), 2)

    target[i], target[j] = target[j], target[i]

    return (a, b)

# Initialize cellular grid
grid = [
    [create_cell() for _ in range(grid_size)]
    for _ in range(grid_size)
]

# Find initial best solution
best = min(
    (cell for row in grid for cell in row),
    key=fitness
)

# Main algorithm
for iteration in range(iterations):

    new_grid = []

    # Update all cells using the old grid
    for r in range(grid_size):
        new_row = []

        for c in range(grid_size):

            # Find neighboring cells
            neighbors = [grid[r][c]]

            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:

                    nr = r + dr
                    nc = c + dc

                    if (0 <= nr < grid_size and
                        0 <= nc < grid_size and
                        (dr != 0 or dc != 0)):

                        neighbors.append(grid[nr][nc])

            # Select the best neighboring solution
            best_neighbor = min(neighbors, key=fitness)

            # Update cell through mutation
            if random.random() < 0.85:
                new_cell = mutate(best_neighbor)
            else:
                new_cell = create_cell()

            new_row.append(new_cell)

            # Update global best
            if fitness(new_cell) < fitness(best):
                best = new_cell

        new_grid.append(new_row)

    # Replace old grid simultaneously
    grid = new_grid

# Display results
print("COLLEGE TIMETABLE OPTIMIZATION")
print("--------------------------------")

print("Class A:")
for i, subject in enumerate(best[0]):
    print("Period", i + 1, ":", subject)

print("\nClass B:")
for i, subject in enumerate(best[1]):
    print("Period", i + 1, ":", subject)

print("\nMinimum Conflicts:", fitness(best))
print("Optimization Completed!")

