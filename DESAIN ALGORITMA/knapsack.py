def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [[0]*(capacity+1) for _ in range(n+1)]

    for i in range(1, n+1):
        for w in range(capacity+1):
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i-1][w],
                               dp[i-1][w-weights[i-1]] + values[i-1])
            else:
                dp[i][w] = dp[i-1][w]

    w = capacity
    selected = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            selected.append(i)
            w -= weights[i-1]

    return dp[n][capacity], selected, capacity - w


weights = [6,5,3,7,4,8,5,9,10,6]
values = [18,14,10,20,12,22,13,25,28,16]
capacity = 40

max_value, items, total_weight = knapsack(weights, values, capacity)

print("Nilai maksimum:", max_value)
print("Item terpilih:", items)
print("Total berat:", total_weight)
