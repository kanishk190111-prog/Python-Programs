def subset_from_mask(items, mask):
    return [item for i, item in enumerate(items) if (mask >> i) & 1]


def power_set(items):
    subsets = []
    for mask in range(1 << len(items)):
        subsets.append(subset_from_mask(items, mask))
    return subsets


def bit_probe(n, pos):
    return (n >> pos) & 1


def bit_diff(a, b):
    return (a ^ b).bit_count()


items = [1, 2, 3]
print(power_set(items))
print(subset_from_mask([1, 2, 3, 4, 5], 0b10011))
print(bit_probe(0b10100, 2))
print(bit_diff(4, 3))