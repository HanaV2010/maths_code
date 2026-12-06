import random

def simulate_chaos_game(iterations=10000):
    vertices = [(0.0, 0.0), (100.0, 173.2), (200.0, 0.0)]
    x, y = 50.0, 50.0
    
    for _ in range(iterations):
        vx, vy = random.choice(vertices)
        x = (x + vx) / 2.0
        y = (y + vy) / 2.0
        
    print(f"Generated {iterations} points. Final coordinate: ({x:.2f}, {y:.2f})")

simulate_chaos_game()