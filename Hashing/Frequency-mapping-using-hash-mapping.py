# Frequency Counter Using Hash Map.


def frequency_counter(arr):

    frequency = {}

    for num in arr:

        frequency[num] = frequency.get(num, 0) + 1

    return frequency


numbers = [10, 20, 10, 30, 20, 10]

result = frequency_counter(numbers)

print("Element frequencies:")

for num, count in result.items():
    print(num, ":", count)