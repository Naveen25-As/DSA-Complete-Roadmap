# Check whether parentheses are balanced using a stack.

def is_valid(expression):
    stack = []

    pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for character in expression:

        if character in "({[":
            stack.append(character)

        elif character in ")}]":

            if not stack:
                return False

            if stack.pop() != pairs[character]:
                return False

    return len(stack) == 0


expression = "{[()]}"

if is_valid(expression):
    print("Valid parentheses")
else:
    print("Invalid parentheses")