def buble(arr):
    for i in range(0, len(arr)):
        for j in range(len(arr)-1, i-1, -1):
            if arr[j-1] > arr[j]:
                arr[j-1], arr[j] = arr[j], arr[j-1]

arr = [3, 5, 2, 1, 4] 
buble(arr)
print(arr)