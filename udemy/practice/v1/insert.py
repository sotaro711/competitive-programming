def insert_sort(arr):
    for i in range(1, len(arr)):
        insert(arr, i)

def insert(arr, i):
    tmp = arr[i]
    for j in range(i-1, -1, -1):
        # if arr[j-1] <= tmp and arr[j] > tmp:
        #     # arr[j+1] = arr[j]
        #     # arr[j] = tmp
        #     # break

        if tmp < arr[j]:
            arr[j+1] = arr[j]
        else:
            arr[j+1] = tmp
            break
    else:
        arr[0] = tmp

arr = [3, 5, 2, 1, 4]
insert_sort(arr)
print(arr)

