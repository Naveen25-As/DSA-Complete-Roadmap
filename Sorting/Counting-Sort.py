# Counting Sort.

def counting_sort(arr):

    if not arr:
        return arr

    minimum = min(arr)
    maximum = max(arr)

    range_size = maximum - minimum + 1

    count = [0] * range_size

    # Count the frequency of each element
    for num in arr:
        count[num - minimum] += 1

    # Reconstruct the sorted array
    index = 0

    for i in range(range_size):

        while count[i] > 0:

            arr[index] = i + minimum

            index += 1
            count[i] -= 1

    return arr


numbers = [4, 2, 2, 8, 3, 3, 1]

print("Original array:", numbers)

counting_sort(numbers)

print("Sorted array:", numbers)