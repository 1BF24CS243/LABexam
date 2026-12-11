
import random
import math

def objective(x):
    return x ** 2

def simulated_annealing(x, temperature, cooling_rate):
    current = x
    best = x
    iteration = 0

    print("\nInitial Solution:", current)
    print("Initial Cost:", objective(current))

    while temperature > 0.1:
        iteration += 1

        neighbor = current + random.uniform(-1, 1)
        delta = objective(neighbor) - objective(current)

        if delta < 0:
            current = neighbor
            accepted = "Yes"
        else:
            probability = math.exp(-delta / temperature)

            if random.random() < probability:
                current = neighbor
                accepted = "Yes"
            else:
                accepted = "No"

        if objective(current) < objective(best):
            best = current

        print("\nIteration:", iteration)
        print("Current x:", round(current, 4))
        print("Neighbor:", round(neighbor, 4))
        print("Cost:", round(objective(current), 4))
        print("Temperature:", round(temperature, 4))
        print("Accepted:", accepted)

        temperature *= cooling_rate

    print("\nFinal Best Solution:", round(best, 4))
    print("Minimum Value:", round(objective(best), 6))


x = float(input("Enter initial value of x: "))
temperature = float(input("Enter initial temperature: "))
cooling_rate = float(input("Enter cooling rate (0 to 1): "))

if temperature <= 0.1 or not 0 < cooling_rate < 1:
    print("Invalid temperature or cooling rate")
else:
    simulated_annealing(x, temperature, cooling_rate)
