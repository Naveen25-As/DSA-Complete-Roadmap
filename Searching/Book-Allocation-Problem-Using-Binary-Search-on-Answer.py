# Book Allocation Problem Using Binary Search on Answer.

def can_allocate(arr, students, maximum_pages):

    student_count = 1
    current_pages = 0

    for pages in arr:

        if pages > maximum_pages:
            return False

        if current_pages + pages <= maximum_pages:
            current_pages += pages

        else:
            student_count += 1
            current_pages = pages

    return student_count <= students


def allocate_books(arr, students):

    if not arr or students <= 0 or students > len(arr):
        return -1

    left = max(arr)
    right = sum(arr)

    answer = right

    while left <= right:

        mid = (left + right) // 2

        if can_allocate(arr, students, mid):

            answer = mid
            right = mid - 1

        else:
            left = mid + 1

    return answer


books = [12, 34, 67, 90]

students = 2

result = allocate_books(books, students)

print("Minimum maximum pages:", result)