N = int(input())
A = list(map(int, input().split()))

def bubbleSort(A: list[int], N: int) -> tuple[list[int], int]:
    # 逆の隣接要素が存在する
    flag = 1
    count = 0

    while flag:
        flag = 0

        for i in range(N-1, 0, -1):
            if A[i] < A[i-1]:
                A[i], A[i-1] = A[i-1], A[i]
                count += 1
                # 入れ替えしたらもう一周
                flag = 1
    return A, count

ansA, ansCount = bubbleSort(A, N) 
print(*ansA)
print(ansCount)
