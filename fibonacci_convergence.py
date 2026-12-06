def fibonacci_golden_ratio(limit=10):
    a, b = 1, 1
    print(f"{'n':<5} | {'Ratio (F_n / F_{n-1})':<20}")
    print("-" * 30)
    for i in range(3, limit + 1):
        a, b = b, a + b
        ratio = b / a
        print(f"{i:<5} | {ratio:<20.6f}")

fibonacci_golden_ratio(12)