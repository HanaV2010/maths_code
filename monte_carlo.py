import random

def estimate_pi(num_samples=1000000):
    inside_circle = 0
    
    for _ in range(num_samples):
        x = random.random()
        y = random.random()
        if x**2 + y**2 <= 1.0:
            inside_circle += 1
            
    pi_estimate = 4 * inside_circle / num_samples
    print(f"Samples: {num_samples:,}, Estimated Pi: {pi_estimate:.5f}")

estimate_pi(1_000_000)