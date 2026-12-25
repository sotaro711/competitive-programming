N = int(input())

Rt = []
for i in range(N):
    Rt.append(int(input()))

# 差が全部-1, -2,-1とかだったら0のままになってしまうので初期値はマイナス無限大を取る
min_price = Rt[0]
max_profit = -float('inf')
# for i in Rt:
#     for j in Rt:
#         tmp = i - j
#         if tmp > max:
#             max = tmp

# 5, 3, 1, 3, 4, 3
# O(n**2)だと遅い
# min_priceと、profitを更新し続ける

# min_price = 5
# maxprofit = -2

# min_price = 3
# maxprofit = 1

# min_price = 1
# max_profit = 2

# min_price = 1
# max_profit = 3

for i in range(1, len(Rt)):
    # 今日売った時の利益
    profit = Rt[i] - min_price

    # 最大利益の更新
    if profit > max_profit:
        max_profit = profit

    # 最安値を更新
    if min_price > Rt[i]:
        min_price = Rt[i]

print(max_profit)
    


# for i in range(len(Rt)-1, -1, -1):
#     if i < 
#     for j in range(i-1, -1, -1):
#         diff = Rt[i] - Rt[j]
#         if diff > max_diff:
#             max_diff = diff

