# Selection Sort.

def selection_sort(arr):
    n = len(arr)

    for i in range(n):

        minimum_index = i

        for j in range(i + 1, n):

            if arr[j] < arr[minimum_index]:
                minimum_index = j

        arr[i], arr[minimum_index] = arr[minimum_index], arr[i]

    return arr


numbers = [29, 10, 14, 37, 13]

print("Original array:", numbers)

selection_sort(numbers)

print("Sorted array:", numbers)