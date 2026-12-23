def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Return the index where target is found
    return -1         # Return -1 if target is not in the list

# Example usage
numbers = [10, 25, 30, 45, 50]
target = 30

result = linear_search(numbers, target)

if result != -1:
    print(f"Found at index {result}")
else:
    print("Not found")