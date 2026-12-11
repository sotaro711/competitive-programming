def merge_sort(arr):
    # 真ん中の要素で再起的に分割していく
    # したから順にマージしていく気がする
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    if len(arr) <= 1:
        return arr

    return merge(merge_sort(left), merge_sort(right))

def merge(left, right):
    ans = []
    i = 0
    j = 0
    while (i < len(left) and j != len(right)):
        if left[i] < right[j]:
            ans.append(left[i])
            i += 1
        else:
            ans.append(right[j])
            j += 1

    return ans + left[i:] + right[j:]
    

org_list = [3, 5, 2, 1, 4]
print(merge_sort(org_list))
