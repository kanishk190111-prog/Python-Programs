def find_odd_one(nums):
    result = 0
    for num in nums:
        result ^= num
    return result


def find_odd_two(nums):
    xor_all = 0
    for num in nums:
        xor_all ^= num

    rightmost_bit = xor_all & -xor_all

    group1 = 0
    group2 = 0
    for num in nums:
        if num & rightmost_bit:
            group1 ^= num
        else:
            group2 ^= num

    return group1, group2


list_one = [4, 2, 4, 5, 2]
print("Single odd occurrence:", find_odd_one(list_one))

list_two = [4, 2, 4, 5, 2, 9]
num1, num2 = find_odd_two(list_two)
print("Two odd occurrences:", num1, "and", num2)