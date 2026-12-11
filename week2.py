import numpy as np
from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import cross_val_score
# Load Iris dataset
iris = load_iris()
X = iris.data
y = iris.target
n_features = 4
n_particles = 10
iterations = 30

w = 0.7
c1 = 1.5
c2 = 1.5

# Initialize positions and velocities
positions = np.random.randint(0, 2, (n_particles, n_features))
velocities = np.random.rand(n_particles, n_features)

# Fitness function
def fitness(position):
    if np.sum(position) == 0:
        return 1

    selected = X[:, position == 1]

    model = KNeighborsClassifier(n_neighbors=5)
    accuracy = cross_val_score(model, selected, y, cv=5).mean()

    k = np.sum(position)
    return 0.95 * (1 - accuracy) + 0.05 * (k / 4)

# Initialize personal best
pbest = positions.copy()
pbest_fitness = np.array([fitness(p) for p in positions])

# Initialize global best
best_index = np.argmin(pbest_fitness)
gbest = pbest[best_index].copy()
gbest_fitness = pbest_fitness[best_index]

# PSO iterations
for iteration in range(iterations):

    for i in range(n_particles):

        current_fitness = fitness(positions[i])

        if current_fitness < pbest_fitness[i]:
            pbest[i] = positions[i].copy()
            pbest_fitness[i] = current_fitness

        if current_fitness < gbest_fitness:
            gbest = positions[i].copy()
            gbest_fitness = current_fitness

        r1 = np.random.rand(n_features)
        r2 = np.random.rand(n_features)

        velocities[i] = (
            w * velocities[i]
            + c1 * r1 * (pbest[i] - positions[i])
            + c2 * r2 * (gbest - positions[i])
        )

        # Sigmoid function
        sigmoid = 1 / (1 + np.exp(-velocities[i]))

        # Update binary position
        positions[i] = (np.random.rand(n_features) < sigmoid).astype(int)

# Display results
selected_features = [
    iris.feature_names[i]
    for i in range(n_features)
    if gbest[i] == 1
]

accuracy = cross_val_score(
    KNeighborsClassifier(n_neighbors=5),
    X[:, gbest == 1],
    y,
    cv=5
).mean()

print("BINARY PARTICLE SWARM OPTIMIZATION")
print("---------------------------------")
print("Best Feature Subset:", gbest)
print("Selected Features:", selected_features)
print("Classification Accuracy:", round(accuracy * 100, 2), "%")
print("Minimum Fitness:", round(gbest_fitness, 4))
print("Optimization Completed!")

