## Add all elements in an array using recursion

arr = list(range(10)) ## arr = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

def add(arr):
    
    ## Base case: When not do do recursion
    if not arr:
        return 0

    ## Recursive case: When to do recursion
    first = arr[0]
    arr.pop(0)               ## When you pop it, element will be deleted from the array/list.
    rest = arr
    return first + add(rest)  ## Add first element + rest of elements and return them

print(add(arr))