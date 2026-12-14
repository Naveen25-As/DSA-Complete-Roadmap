#  Generate All Permutations Using Recursion.

def generate_permutations(arr):

    result = []

    def backtrack(start):

        # Base case
        if start == len(arr):
            result.append(arr.copy())
            return

        for i in range(start, len(arr)):

            # Choose an element
            arr[start], arr[i] = arr[i], arr[start]

            # Explore the remaining positions
            backtrack(start + 1)

            # Undo the choice
            arr[start], arr[i] = arr[i], arr[start]

    backtrack(0)

    return result


numbers = [1, 2, 3]

permutations = generate_permutations(numbers)

print("All permutations:")

for permutation in permutations:
    print(permutation)

print("Total permutations:", len(permutations))