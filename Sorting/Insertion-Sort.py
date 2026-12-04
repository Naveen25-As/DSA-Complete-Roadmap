# Insertion Sort.

def insertion_sort(arr):

    for i in range(1, len(arr)):

        key = arr[i]

        j = i - 1

        # Move larger elements one position to the right
        while j >= 0 and arr[j] > key:

            arr[j + 1] = arr[j]

            j -= 1

        arr[j + 1] = key

    return arr


numbers = [12, 11, 13, 5, 6]

print("Original array:", numbers)

insertion_sort(numbers)

print("Sorted array:", numbers)