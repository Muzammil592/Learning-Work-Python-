import random

def createpopulation(size, length):
    population = []
    for _ in range(size):
        individual = ""
        for _ in range(length):
            individual += random.choice('01')
        population.append(individual)
    return population

def calculatefitness(individual):
    total = 0
    for bit in individual:
        total += int(bit)
    return total

def selectparents(population, fitnessscores):
    total = sum(fitnessscores)
    probabilities = [score / total for score in fitnessscores]
    selected = []
    for _ in range(len(population) // 2):
        pick = random.uniform(0, 1)
        cumulative = 0
        for i, prob in enumerate(probabilities):
            cumulative += prob
            if cumulative >= pick:
                selected.append(population[i])
                break
    return selected

def performcrossover(parent1, parent2):
    point = random.randint(1, len(parent1) - 1)
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    return child1, child2

def applymutation(individual, rate=0.01):
    mutated = ""
    for bit in individual:
        if random.random() < rate:
            mutated += '1' if bit == '0' else '0'
        else:
            mutated += bit
    return mutated

def geneticalgorithm(popsize, strlen, generations):
    population = createpopulation(popsize, strlen)
    for gen in range(generations):
        fitnessscores = [calculatefitness(ind) for ind in population]
        parents = selectparents(population, fitnessscores)
        next_gen = []
        while len(next_gen) < popsize:
            p1, p2 = random.sample(parents, 2)
            c1, c2 = performcrossover(p1, p2)
            next_gen.append(applymutation(c1))
            next_gen.append(applymutation(c2))
        population = next_gen[:popsize]
        print(f"Generation {gen + 1}: Best Fitness = {max(fitnessscores)}")

def optimizecrops(popsize, generations):
    population = createpopulation(popsize, 4)
    fitnessvalues = [12, 15, 20, 8]
    for gen in range(generations):
        total = sum(fitnessvalues)
        probabilities = [fit / total for fit in fitnessvalues]
        print(f"Generation {gen + 1}")
        cumulative = 0
        for ind, fit, prob in zip(population, fitnessvalues, probabilities):
            cumulative += prob
            print(f"Individual: {ind}, Fitness: {fit}, Cumulative Probability: {cumulative:.3f}")
        print()

# Task 1
geneticalgorithm(popsize=10, strlen=8, generations=10)
# Task 2
optimizecrops(popsize=4, generations=5)
