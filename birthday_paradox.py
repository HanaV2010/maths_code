import random

def birthday_paradox_sim(num_people, trials=10000):
    matches = 0
    for _ in range(trials):
        birthdays = [random.randint(1, 365) for _ in range(num_people)]
        if len(birthdays) != len(set(birthdays)):
            matches += 1
            
    probability = (matches / trials) * 100
    print(f"Group size {num_people}: {probability:.2f}% chance")

birthday_paradox_sim(23)