# 安定なソートとは何か

N = int(input())
cards1 = input().split()
cards2 = cards1.copy()

def BubbleSort(N, C):
    for i in range(0, N):
        for j in range(N-1, i, -1):
            if int(C[j-1][1]) > int(C[j][1]):
                C[j-1], C[j] = C[j], C[j-1]
    return C

def SelectionSort(N, C):
    for i in range(0, N):
        minj = i
        for j in range(i, N):
            if int(C[minj][1]) > int(C[j][1]):
                minj = j
        if minj != i:
            C[minj], C[i] = C[i], C[minj]
        # print(C)
    return C

BubbleCards = BubbleSort(N, cards1)
SelectionCards = SelectionSort(N, cards2)

print(*BubbleCards)
print("Stable")

print(*SelectionCards)
if BubbleCards != SelectionCards:
    print("Not stable")
else:
    print("Stable")