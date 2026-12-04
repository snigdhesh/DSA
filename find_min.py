arr = [5, 2, 7, 3, 6, 22, 4, 3]

print(arr)

# Put aside first one
smallest = arr[0]
smallest_index = 0

# Loop through other elements while checking each one with first value.
# If match found - just swith value and index varibles to that.
for i in range(1, len(arr)):
    if(arr[i] < smallest):
        smallest = arr[i]
        smallest_index = i

print("smallest number in array is ", arr[smallest_index])