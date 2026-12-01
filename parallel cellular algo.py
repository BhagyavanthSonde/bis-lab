import numpy as np

grid = np.array([
    [0, 0, 0, 0, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0]
])

start = (0, 0)
goal = (4, 4)

n = len(grid)
dist = np.full((n, n), np.inf)
dist[goal] = 0

directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

def neighbours(i, j):
    for dx, dy in directions:
        x, y = i + dx, j + dy

        if 0 <= x < n and 0 <= y < n:
            if grid[x, y] == 0:
                yield (x, y)

while True:
    new_dist = dist.copy()

    for i in range(n):
        for j in range(n):
            if grid[i, j] == 0:
                for x, y in neighbours(i, j):
                    new_dist[i, j] = min(
                        new_dist[i, j], dist[x, y] + 1
                    )

    if np.array_equal(dist, new_dist):
        break

    dist = new_dist

if np.isinf(dist[start]):
    print("No path found")

else:
    path = [start]
    current = start

    while current != goal:
        current = min(
            neighbours(*current),
            key=lambda p: dist[p]
        )
        path.append(current)

    print("Shortest Path:", path)
    print("Path Length:", len(path) - 1)

    result = grid.astype(str)
    result[grid == 1] = "X"
    result[grid == 0] = "."

    for p in path:
        result[p] = "*"

    result[start] = "S"
    result[goal] = "G"

    for row in result:
        print(" ".join(row))