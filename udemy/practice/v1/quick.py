def quick_sort(arr):
    if len(arr) <= 1:
        # 配列で返したい
        return arr

    pivot = arr[0]
    left, right = divide(arr, pivot)

    return quick_sort(left) + [pivot] + quick_sort(right)

def divide(arr, p):
    left = []
    right = []

    for i in range(1, len(arr)):
        if p >= arr[i]:
            left.append(arr[i])
        if p < arr[i]:
            right.append(arr[i])

    return left, right

org_list = [3, 1, 3, 2]
print(quick_sort(org_list))

# 最悪計算量：O(n**2)
# (n/2) * (n+1)
# 