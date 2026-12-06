# Quick Sort.

def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    pivot = arr[-1]

    smaller = []
    greater = []

    for num in arr[:-1]:

        if num <= pivot:
            smaller.append(num)

        else:
            greater.append(num)

    return quick_sort(smaller) + [pivot] + quick_sort(greater)


numbers = [10, 7, 8, 9, 1, 5]

print("Original array:", numbers)

sorted_array = quick_sort(numbers)

print("Sorted array:", sorted_array)