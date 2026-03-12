import random
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from collections import deque
ROWS, COLS = 21, 21
# ----------- MAZE GENERATION (DFS) -----------
def generate_maze(rows, cols):
    maze = [[1]*cols for _ in range(rows)]

    def dfs(r, c):
        maze[r][c] = 0
        directions = [(2,0),(-2,0),(0,2),(0,-2)]
        random.shuffle(directions)

        for dr, dc in directions:
            nr, nc = r+dr, c+dc
            if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == 1:
                maze[r+dr//2][c+dc//2] = 0
                dfs(nr, nc)

    dfs(0, 0)
    return maze


# ----------- BFS SOLVER -----------
def bfs_steps(maze):
    rows, cols = len(maze), len(maze[0])
    start = (0, 0)
    end = (rows-1, cols-1)

    queue = deque([start])
    visited = {start: None}
    steps = []

    directions = [(1,0),(-1,0),(0,1),(0,-1)]

    while queue:
        r, c = queue.popleft()
        steps.append((r, c))

        if (r, c) == end:
            break

        for dr, dc in directions:
            nr, nc = r+dr, c+dc

            if (0 <= nr < rows and
                0 <= nc < cols and
                maze[nr][nc] == 0 and
                (nr, nc) not in visited):

                queue.append((nr, nc))
                visited[(nr, nc)] = (r, c)

    # reconstruct path
    path = []
    node = end
    while node:
        path.append(node)
        node = visited.get(node)

    return steps, path[::-1]


# ----------- VISUALIZATION -----------
maze = generate_maze(ROWS, COLS)
steps, path = bfs_steps(maze)

fig, ax = plt.subplots()
grid = [row[:] for row in maze]

img = ax.imshow(grid)
ax.set_title("Maze Solver")


def update(frame):
    r, c = steps[frame]
    grid[r][c] = 2
    img.set_array(grid)
    return [img]


ani = animation.FuncAnimation(
    fig,
    update,
    frames=len(steps),
    interval=30,
    repeat=False
)

plt.show()