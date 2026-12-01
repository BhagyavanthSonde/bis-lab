import random

random.seed(42)

tasks = [10, 20, 30, 40, 50, 60]
servers = 3
population_size = 20
generations = 50

def fitness(chromosome):
    loads = [0] * servers

    for i in range(len(tasks)):
        loads[chromosome[i]] += tasks[i]

    return max(loads)

population = [
    [random.randrange(servers) for t in tasks]
    for i in range(population_size)
]

initial = min(population, key=fitness)
print("Initial Maximum Load:", fitness(initial))

for g in range(generations):
    population.sort(key=fitness)
    new_population = population[:2]

    while len(new_population) < population_size:
        p1, p2 = random.sample(population[:5], 2)

        point = random.randint(1, len(tasks)-1)
        child = p1[:point] + p2[point:]

        if random.random() < 0.3:
            pos = random.randrange(len(tasks))
            child[pos] = random.randrange(servers)

        new_population.append(child)

    population = new_population

best = min(population, key=fitness)

loads = [0] * servers

for i in range(len(tasks)):
    loads[best[i]] += tasks[i]

for i in range(servers):
    print("Server", i+1, "Load:", loads[i])

print("Optimized Maximum Load:", max(loads))