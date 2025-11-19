# Input: prices = [7,1,5,3,6,4]
# Output: 5
# Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
# Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.

prices = [7,1,5,3,6,4]
# profit=0
# bp=prices[0]
# for p in prices[1:]:
#     if bp>p:
#         bp=p
#     profit=max(profit,p-bp)
# print(profit)
p=0
bp=prices[0]
for i in prices[1:]:
    if bp>i:
        bp=i
    p=max(p,i-bp)
print(p)












