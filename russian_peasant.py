def russian_peasant_multiply(n: int, m: int) -> int:
    if n < 0 or m < 0:
        raise ValueError("Inputs must be non-negative.")
    if n == 0 or m == 0:
        return 0

    result = 0
    while n > 0:
        if n % 2 == 1:      # Check if n is odd
            result += m     # Add current m to result
        n //= 2             # Halve n
        m += m              # Double m without '*'
    return result

print(russian_peasant_multiply(50, 65))  # 3250
print(russian_peasant_multiply(16, 12))  # 192
print(russian_peasant_multiply(1, 65))   # 65
print(russian_peasant_multiply(0, 65))   # 0
