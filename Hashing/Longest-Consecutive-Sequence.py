# Longest Consecutive Sequence.

def longest_consecutive(arr):

    numbers = set(arr)

    longest_length = 0

    for num in numbers:

        # Start only if the previous number does not exist
        if num - 1 not in numbers:

            current_num = num
            current_length = 1

            while current_num + 1 in numbers:

                current_num += 1
                current_length += 1

            longest_length = max(longest_length, current_length)

    return longest_length


numbers = [100, 4, 200, 1, 3, 2]

result = longest_consecutive(numbers)

print("Original array:", numbers)
print("Longest consecutive sequence length:", result)