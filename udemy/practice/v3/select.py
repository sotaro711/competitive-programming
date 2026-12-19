def selct_sort(arr):
    for i in range(0, len(arr)):
        find_min(arr, i)
    return arr

def find_min(arr, i):
    min_i = i
    for j in range(i+1, len(arr)):
        if arr[min_i] > arr[j]:
            min_i = j
    arr[min_i], arr[i] = arr[i], arr[min_i]

org_list = [3, 5, 2, 1, 4]
print(selct_sort(org_list))

# 計算量：O(n**2) (最悪ではなく常にか、、)
# (n/2)*(n-1)
# 交換回数は最大n回