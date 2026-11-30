# Search in a Rotated Sorted Array.

def search_rotated_array(arr, target):

    left = 0
    right = len(arr) - 1

    while left <= right:

        mid = (left + right) // 2

        if arr[mid] == target:
            return mid

        # Check if the left half is sorted
        if arr[left] <= arr[mid]:

            # Target belongs to the left sorted half
            if arr[left] <= target < arr[mid]:
                right = mid - 1

            else:
                left = mid + 1

        # Otherwise, the right half is sorted
        else:

            # Target belongs to the right sorted half
            if arr[mid] < target <= arr[right]:
                left = mid + 1

            else:
                right = mid - 1

    return -1


numbers = [4, 5, 6, 7, 0, 1, 2]

target = 0

result = search_rotated_array(numbers, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")