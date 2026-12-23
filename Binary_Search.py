# def linear_search(arr, target):
#     for i in range(len(arr)):
#         if arr[i] == target:
#             return i  # Return the index where target is found
#     return -1         # Return -1 if target is not in the list

# # Example usage
# numbers = [10, 25, 30, 45, 50]
# target = 30

# result = linear_search(numbers, target)

# if result != -1:
#     print(f"Found at index {result}")
# else:
#     print("Not found")

def binarySearch(arr, target):
    if len(arr)<=1:
        print('enter valid arr')
        return

    left = 0    
    right = len(arr)-1

    while left <= right:
        mid = (left+right) // 2

        if arr[mid]==target:
            print("element found at index:",mid)
            return
        if target>arr[mid]:
            left = mid+1
        else:
            right = mid-1

    else:
        print('element not found')

binarySearch([10,20,30,40,55,60],55)