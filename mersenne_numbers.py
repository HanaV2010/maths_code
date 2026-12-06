def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def find_mersenne_numbers(limit):
    mersenne_results = []
    print(f"{'n':<5} | {'Mersenne Number (2^n - 1)':<25} | {'Is Prime?'}")
    print("-" * 50)
    
    for n in range(1, limit + 1):
        m_n = (2**n) - 1
        prime_status = is_prime(m_n)
        mersenne_results.append((n, m_n, prime_status))
        print(f"{n:<5} | {m_n:<25} | {prime_status}")
        
    return mersenne_results

find_mersenne_numbers(15)