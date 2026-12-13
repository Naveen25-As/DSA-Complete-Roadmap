# Generate All Subsets Using Recursion.

def generate_subsets(arr):

    result = []
    current = []

    def backtrack(index):

        # Base case
        if index == len(arr):
            result.append(current.copy())
            return

        # Include the current element
        current.append(arr[index])
        backtrack(index + 1)

        # Exclude the current element
        current.pop()
        backtrack(index + 1)

    backtrack(0)

    return result


numbers = [1, 2, 3]

subsets = generate_subsets(numbers)

print("All subsets:")

for subset in subsets:
    print(subset)

print("Total subsets:", len(subsets))