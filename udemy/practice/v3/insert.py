def insert_sort(arr):
    for i in range(1, len(arr)):
        move(arr, i)
    return arr

def move(arr, i):
    tmp = arr[i]
    for j in range(i-1, -1, -1):
        if arr[j] > tmp:
            arr[j+1] = arr[j]
        else:
            arr[j+1] = tmp
            break
    else:
        arr[0] = tmp

org_list = [3, 5, 2, 1, 4]
print(insert_sort(org_list))

# 最悪計算量：1+2+...+(n-1) = (n/2)*(n) = O(n**2)