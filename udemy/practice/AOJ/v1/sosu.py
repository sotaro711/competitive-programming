import math

# 素数を出力するプログラム
# 
N = int(input())

arr = []
for i in range(N):
    arr.append(int(input()))

# 素数は、sqrt()まで全て割り切れなかったもの。
ans = 0
for i in arr:
    for j in range(2, math.isqrt(i)+1):
         if i % j == 0:
             break
    else:
        ans += 1

print(ans)