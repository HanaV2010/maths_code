def collatz_steps(n):
    steps = 0
    current = n
    while current > 1:
        if current % 2 == 0:
            current = current // 2
        else:
            current = 3 * current + 1
        steps += 1
    return steps

n = 27
print(collatz_steps(n))