def buble_sort(arr):
    for i in range(0, len(arr)):
        sort(arr, i)
    return arr

def sort(arr, i):
    for j in range(len(arr)-1, i-1, -1):
        if arr[j-1] > arr[j]:
            arr[j-1], arr[j] = arr[j], arr[j-1]

org_list = [3, 5, 2, 1, 4]
print(buble_sort(org_list))

# 計算量：((n-1)/2) * (n) より、O(n**2)