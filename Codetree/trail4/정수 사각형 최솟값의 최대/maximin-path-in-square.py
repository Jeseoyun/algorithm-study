import copy

n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.
inf = float('inf')
dp = [[inf]*n for _ in range(n)]
dp[0][0] = grid[0][0]

# 1열: 위에서 밑으로만
for i in range(n):
    dp[i][0] = min(grid[i][0], dp[i-1][0])

# 1행: 오른쪽으로만
for j in range(n):
    dp[0][j] = min(grid[0][j], dp[0][j-1])

for i in range(1, n):
    for j in range(1, n):
        dp[i][j] = min(grid[i][j], max(dp[i-1][j], dp[i][j-1]))

print(dp[n-1][n-1])