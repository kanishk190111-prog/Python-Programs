def clear_rightmost_set_bit(n):
    return n & (n - 1) if n > 0 else 0


def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0


def is_power_of_four(n):
    return is_power_of_two(n) and (n & 0x55555555) != 0


def is_power_of_eight(n):
    return is_power_of_two(n) and (n & 0x49249249) != 0


def binary_exponentiation(base, exp):
    if exp < 0:
        return 1 / binary_exponentiation(base, -exp)
    result = 1
    while exp > 0:
        if exp & 1:
            result *= base
        base *= base
        exp >>= 1
    return result


def scan_number(n):
    print(f"n={n}: clear={clear_rightmost_set_bit(n)}, p2={is_power_of_two(n)}, p4={is_power_of_four(n)}, p8={is_power_of_eight(n)}")


for num in [0, 1, 2, 4, 6, 8, 16, 64]:
    scan_number(num)

print(binary_exponentiation(2, 10))
print(binary_exponentiation(3, 5))