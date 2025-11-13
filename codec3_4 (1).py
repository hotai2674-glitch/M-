import pygame
from collections import deque

# --- Cấu hình ---
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 12, 12
CELL_SIZE = WIDTH // COLS
FPS = 60
VISUAL_DELAY = 50  # ms

# --- Màu sắc ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
GRAY = (169, 169, 169)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

pygame.init()
WIN = pygame.display.set_mode((WIDTH, HEIGHT + 50))  # Thêm 50px cho nút bấm
pygame.display.set_caption("Maze DFS/BFS Visualization")
clock = pygame.time.Clock()

# --- Khởi tạo mê cung ---
maze = [[0 for _ in range(COLS)] for _ in range(ROWS)]
start = None
end = None

# --- Hàm vẽ ô ---
def draw_cell(x, y, color):
    pygame.draw.rect(WIN, color, (x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE))
    pygame.draw.rect(WIN, BLACK, (x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)

# --- Vẽ toàn bộ lưới và nút ---
def draw_maze():
    WIN.fill(WHITE)
    for i in range(ROWS):
        for j in range(COLS):
            if maze[i][j] == 1:
                draw_cell(i, j, BLACK)
            else:
                draw_cell(i, j, WHITE)
    if start:
        draw_cell(start[0], start[1], GREEN)
    if end:
        draw_cell(end[0], end[1], RED)
    # Vẽ nút
    pygame.draw.rect(WIN, BLUE, (50, HEIGHT + 10, 100, 30))  # DFS
    pygame.draw.rect(WIN, BLUE, (200, HEIGHT + 10, 100, 30))  # BFS
    pygame.draw.rect(WIN, BLUE, (350, HEIGHT + 10, 100, 30))  # Reset
    # Text nút
    font = pygame.font.SysFont(None, 24)
    WIN.blit(font.render("DFS", True, WHITE), (80, HEIGHT + 15))
    WIN.blit(font.render("BFS", True, WHITE), (230, HEIGHT + 15))
    WIN.blit(font.render("Reset", True, WHITE), (380, HEIGHT + 15))
    pygame.display.update()

# --- Lấy các ô lân cận ---
def get_neighbors(x, y):
    neighbors = []
    for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx, ny = x+dx, y+dy
        if 0 <= nx < ROWS and 0 <= ny < COLS and maze[nx][ny] == 0:
            neighbors.append((nx, ny))
    return neighbors

# --- Vẽ đường đi từ parent ---
def draw_path(end, parent):
    node = end
    while node in parent and parent[node]:
        draw_cell(node[0], node[1], YELLOW)
        node = parent[node]
        pygame.display.update()
        pygame.time.delay(VISUAL_DELAY)

# --- DFS ---
def visualize_dfs():
    if not start or not end:
        return
    stack = [start]
    visited = set()
    parent = {start: None}
    while stack:
        x, y = stack.pop()
        if (x, y) in visited:
            continue
        visited.add((x, y))
        draw_cell(x, y, BLUE) #ô đang thăm
        pygame.display.update()
        pygame.time.delay(VISUAL_DELAY)
        if (x, y) == end:
            draw_path(end, parent)
            return
        for nx, ny in get_neighbors(x, y):
            if (nx, ny) not in visited:
                stack.append((nx, ny))
                parent[(nx, ny)] = (x, y)
        draw_cell(x, y, GRAY) #ô đã thăm
        pygame.display.update()

# --- BFS ---
def visualize_bfs():
    if not start or not end:
        return
    queue = deque([start])
    parent = {start: None}
    visited = set([start])
    while queue:
        x, y = queue.popleft()
        draw_cell(x, y, BLUE)
        pygame.display.update()
        pygame.time.delay(VISUAL_DELAY)
        if (x, y) == end:
            draw_path(end, parent) #đường đi cuối cùng từ Start → End
            return
        for nx, ny in get_neighbors(x, y):
            if (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny))
                parent[(nx, ny)] = (x, y)
        draw_cell(x, y, GRAY)
        pygame.display.update()

# --- Main loop ---
running = True
dragging = False
while running:
    clock.tick(FPS)
    draw_maze()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Vẽ tường bằng chuột trái
        if pygame.mouse.get_pressed()[0]:
            x, y = pygame.mouse.get_pos()
            if y < HEIGHT:
                i, j = x // CELL_SIZE, y // CELL_SIZE
                if (i, j) != start and (i, j) != end:
                    maze[i][j] = 1

        # Xử lý click
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            # DFS
            if 50 <= x <= 150 and HEIGHT + 10 <= y <= HEIGHT + 40:
                visualize_dfs()
            # BFS
            elif 200 <= x <= 300 and HEIGHT + 10 <= y <= HEIGHT + 40:
                visualize_bfs()
            # Reset
            elif 350 <= x <= 450 and HEIGHT + 10 <= y <= HEIGHT + 40:
                maze = [[0 for _ in range(COLS)] for _ in range(ROWS)]
                start = None
                end = None
            # Chọn Start/End
            elif y < HEIGHT:
                i, j = x // CELL_SIZE, y // CELL_SIZE
                if not start:
                    start = (i, j)
                elif not end:
                    end = (i, j)

pygame.quit()
