# Reverse a String Using Recursion.


def reverse_string(text):

    # Base case
    if len(text) <= 1:
        return text

    # Recursive case
    return reverse_string(text[1:]) + text[0]


text = "Python"

result = reverse_string(text)

print("Original string:", text)
print("Reversed string:", result)