# minヒープ　親 <= 子
# ボトムアップに見る

def build_min_build(arr):
    for i in reversed(range(len())):
        min_heapfy(arr, i)

def min_heapfy(arr, i):
    left = i*2 + 1
    right = i*2 + 2

    smallest = i
    length = len(arr) - 1

    if left <= length and smallest > arr[left]:
        smallest = left
    if right <= length and smallest > arr[right]:
        smallest = right

    if smallest != i:
        arr[i], arr[smallest] = arr[smallest], arr[i]
        min_heapfy(arr, smallest)


    


org_list =  [17, 11, 12, 5, 14, 9, 6, 16, 4, 10, 1, 19, 13, 15, 0, 2, 3, 18, 7, 8] 