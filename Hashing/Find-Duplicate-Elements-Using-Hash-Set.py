# Find Duplicate Elements Using Hash Set.

def find_duplicates(arr):

    seen = set()
    duplicates = set()
    result = []

    for num in arr:

        if num in seen:

            if num not in duplicates:
                result.append(num)
                duplicates.add(num)

        else:
            seen.add(num)

    return result


numbers = [10, 20, 30, 20, 40, 10, 50]

result = find_duplicates(numbers)

print("Original array:", numbers)
print("Duplicate elements:", result)