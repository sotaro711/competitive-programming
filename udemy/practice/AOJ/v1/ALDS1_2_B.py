N = int(input())
A = list(map(int, input().split()))

def selectionSort(N, A):
    count = 0
    for i in range(0, N):
        minj = i
        for j in range(i, N):
            if A[minj] > A[j]:
                minj = j

        if minj != i:
            A[minj], A[i] = A[i], A[minj]
            count += 1
    return A, count

ansA, ansCount = selectionSort(N, A)
print(*ansA)
print(ansCount)