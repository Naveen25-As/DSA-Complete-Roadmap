# Intersection of Two Arrays.

def intersection(arr1, arr2):

    set1 = set(arr1)

    result = []
    added = set()

    for num in arr2:

        if num in set1 and num not in added:

            result.append(num)
            added.add(num)

    return result


arr1 = [1, 2, 2, 3, 4, 5]

arr2 = [2, 2, 3, 5, 6]

result = intersection(arr1, arr2)

print("First array:", arr1)
print("Second array:", arr2)
print("Intersection:", result)