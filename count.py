## Get total count of elements in an array using recursion

arr = list(range(100)) # arr = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

def total_count(arr):
    if not arr:
        return 0
    else:
        arr.pop() # Even when you count in mind, you remove or ignore the element which is already counted.
        return 1 + total_count(arr)

print(total_count(arr))