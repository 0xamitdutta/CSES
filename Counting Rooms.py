import sys
sys.setrecursionlimit(10**6 + 10)

def dfs(i, j):
    if i < 0 or j < 0 or i >= m or j >= n or grid[i][j] != '.':
        return

    grid[i][j] = '#'
    for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
        nx, ny = i + dx, j + dy
        dfs(nx, ny)

m, n = map(int, input().split())
grid = [list(input().strip()) for _ in range(m)]

count = 0
for i in range(m):
    for j in range(n):
        if grid[i][j] == '.':
            dfs(i, j)
            count += 1
print(count)

