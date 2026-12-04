## print all elements in an array using recursion

arr = list(range(10)) # arr = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

def log(arr):

    ## Base case: When not to run recursion
    if not arr:
        return

    ## Recursive case: When to run recursion
    print(arr[0])
    arr.pop(0)
    log(arr)

log(arr)