is_prime = [True] * 100
is_prime[0] = False
is_prime[1] = False

crossings = 0

for i in range(2, 10):
    if is_prime[i]:
        for j in range(i * i, 100, i):
            crossings += 1
            is_prime[j] = False

primes = []
for num in range(10, 100):
    if is_prime[num]:
        primes.append(num)

print("Two-digit primes:", primes)
print("Total count:", len(primes))
print("Total crossings:", crossings)