def select_sort(arr):
    # 一番端っこの数をそのあとの配列と比較して小さいものと入れ替える
    for i in range(0, len(arr)):
        swap(arr, i)

# arr = [0, 1, 2, 3]
# print(len(arr))

# for i in range(0, len(arr)):
#     arr[i] += 1
#     print(arr[i])

def swap(arr, i):
    min = i
    for j in range(i, len(arr)):
        if arr[min] > arr[j]:
            min = j
    arr[i], arr[min] = arr[min], arr[i]

arr = [3, 5, 2, 1, 4]
select_sort(arr)
print(arr)