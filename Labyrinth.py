import sys
from collections import deque

sys.setrecursionlimit(10**6 + 10)
input = sys.stdin.readline

'''def dfs(i, j):
    if grid[i][j] == 'B':
        return True
    
    grid[i][j] = '#'
    for dx, dy, dir in [(0, 1, 'R'), (0, -1, 'L'), (1, 0, 'D'), (-1, 0, 'U')]:
        nx, ny = i + dx, j + dy
        if nx >= 0 and ny >= 0 and nx < m and ny < n and grid[nx][ny] != '#':
            res.append(dir)
            if dfs(nx, ny):
                return True
            res.pop()

    return False
'''


m, n = map(int, input().split())
grid = [list(input().strip()) for _ in range(m)]

res = []
q = deque()
parent = {}
for i in range(m):
    for j in range(n):
        if grid[i][j] == 'A':
            start = (i, j)
            q.append((i, j))
            parent[start] = None
            break

while q:
    x, y = q.popleft()
    if grid[x][y] == 'B':
        current = (x, y)
        while current != start:
            px, py, dir = parent[current]
            res.append(dir)
            current = (px, py)
        
        res.reverse()
        print("YES")
        print(len(res))
        print(''.join(res))
        sys.exit()

    for dx, dy, dir in [(0, 1, 'R'), (0, -1, 'L'), (1, 0, 'D'), (-1, 0, 'U')]:
        nx, ny = x + dx, y + dy
        if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] != '#' and (nx, ny) not in parent:
            q.append((nx, ny))
            parent[(nx, ny)] = (x, y, dir)


print("NO")
