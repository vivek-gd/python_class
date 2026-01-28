import time
import tracemalloc
import pygame
import queue
import copy

# 定义数码问题的棋盘大小（8数码问题）
BOARD_SIZE_8 = 4

# 定义目标状态（8数码问题）
GOAL_STATE_8 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 0]]


class Puzzle:
    def __init__(self, initial_state):
        self.initial_state = initial_state
        self.board_size = len(initial_state)

    def get_blank_position(self, state):
        for i in range(self.board_size):
            for j in range(self.board_size):
                if state[i][j] == 0:
                    return i, j

    def is_goal_state(self, state):
        return state == GOAL_STATE_8

    def generate_moves(self, state):
        blank_i, blank_j = self.get_blank_position(state)
        moves = []
        if blank_i > 0:
            new_state = copy.deepcopy(state)
            new_state[blank_i][blank_j], new_state[blank_i - 1][blank_j] = new_state[blank_i - 1][blank_j], \
                                                                           new_state[blank_i][blank_j]
            moves.append(new_state)
        if blank_i < self.board_size - 1:
            new_state = copy.deepcopy(state)
            new_state[blank_i][blank_j], new_state[blank_i + 1][blank_j] = new_state[blank_i + 1][blank_j], \
                                                                           new_state[blank_i][blank_j]
            moves.append(new_state)
        if blank_j > 0:
            new_state = copy.deepcopy(state)
            new_state[blank_i][blank_j], new_state[blank_i][blank_j - 1] = new_state[blank_i][blank_j - 1], \
                                                                           new_state[blank_i][blank_j]
            moves.append(new_state)
        if blank_j < self.board_size - 1:
            new_state = copy.deepcopy(state)
            new_state[blank_i][blank_j], new_state[blank_i][blank_j + 1] = new_state[blank_i][blank_j + 1], \
                                                                           new_state[blank_i][blank_j]
            moves.append(new_state)
        return moves

    def depth_first_search(self):
        tracemalloc.start()
        start_time = time.time()
        visited = set()
        stack = [(self.initial_state, [])]
        nodes_searched = 0

        while stack:
            nodes_searched += 1
            current_state, path = stack.pop()
            if self.is_goal_state(current_state):
                end_time = time.time()
                memory_usage = tracemalloc.get_traced_memory()
                tracemalloc.stop()
                return path, nodes_searched, end_time - start_time, memory_usage
            if tuple(map(tuple, current_state)) not in visited:
                visited.add(tuple(map(tuple, current_state)))
                for move in self.generate_moves(current_state):
                    stack.append((move, path + [move]))

    def breadth_first_search(self):
        tracemalloc.start()
        start_time = time.time()
        visited = set()
        queue_ = queue.Queue()
        queue_.put((self.initial_state, []))
        nodes_searched = 0

        while not queue_.empty():
            nodes_searched += 1
            current_state, path = queue_.get()
            if self.is_goal_state(current_state):
                end_time = time.time()
                memory_usage = tracemalloc.get_traced_memory()
                tracemalloc.stop()
                return path, nodes_searched, end_time - start_time, memory_usage
            if tuple(map(tuple, current_state)) not in visited:
                visited.add(tuple(map(tuple, current_state)))
                for move in self.generate_moves(current_state):
                    queue_.put((move, path + [move]))

    def heuristic_search(self, heuristic_func):
        tracemalloc.start()
        start_time = time.time()
        visited = set()
        priority_queue = queue.PriorityQueue()
        priority_queue.put((heuristic_func(self.initial_state), self.initial_state, []))
        nodes_searched = 0

        while not priority_queue.empty():
            nodes_searched += 1
            _, current_state, path = priority_queue.get()
            if self.is_goal_state(current_state):
                end_time = time.time()
                memory_usage = tracemalloc.get_traced_memory()
                tracemalloc.stop()
                return path, nodes_searched, end_time - start_time, memory_usage
            if tuple(map(tuple, current_state)) not in visited:
                visited.add(tuple(map(tuple, current_state)))
                for move in self.generate_moves(current_state):
                    priority_queue.put((heuristic_func(move), move, path + [move]))


# 启发式函数1：曼哈顿距离
def heuristic_manhattan_distance(state):
    distance = 0
    for i in range(BOARD_SIZE_8):
        for j in range(BOARD_SIZE_8):
            value = state[i][j]
            if value != 0:
                goal_i, goal_j = divmod(value - 1, BOARD_SIZE_8)
                distance += abs(i - goal_i) + abs(j - goal_j)
    return distance


# 启发式函数2：错位数码数量
def heuristic_misplaced_tiles(state):
    misplaced_count = 0
    for i in range(BOARD_SIZE_8):
        for j in range(BOARD_SIZE_8):
            if state[i][j] != GOAL_STATE_8[i][j]:
                misplaced_count += 1
    return misplaced_count


# 绘制棋盘函数（用于可视化）
def draw_board(screen, state, cell_size):
    for i in range(BOARD_SIZE_8):
        for j in range(BOARD_SIZE_8):
            value = state[i][j]
            rect = pygame.Rect(j * cell_size, i * cell_size, cell_size, cell_size)
            pygame.draw.rect(screen, (255, 255, 255), rect)
            if value != 0:
                font = pygame.font.Font(None, 60)
                text = font.render(str(value), True, (0, 0, 0))
                text_rect = text.get_rect(center=rect.center)
                screen.blit(text, text_rect)


# 动态演示搜索过程函数
def animate_search(puzzle, search_func, cell_size=100):
    pygame.init()
    screen = pygame.display.set_mode((BOARD_SIZE_8 * cell_size, BOARD_SIZE_8 * cell_size))
    pygame.display.set_caption("8数码问题搜索过程")

    path, nodes_searched, search_time, memory_usage = search_func()

    for state in path:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        screen.fill((0, 0, 0))
        draw_board(screen, state, cell_size)
        pygame.display.flip()
        pygame.time.wait(500)

    print(f"搜索节点数: {nodes_searched}")
    print(f"搜索时间: {search_time}秒")
    print(f"内存占用: {memory_usage[0]}字节")
    pygame.quit()


# 示例初始状态（8数码问题）
initial_state_8 = [[1, 2, 3, 9], [4, 0, 5, 10], [6, 7, 8, 11], [12, 13, 14, 15]]

puzzle_8 = Puzzle(initial_state_8)

# 深度优先搜索测试
print("深度优先搜索:")
path_dfs, nodes_searched_dfs, search_time_dfs, memory_usage_dfs = puzzle_8.depth_first_search()
print(f"路径: {path_dfs}")
print(f"搜索节点数: {nodes_searched_dfs}")
print(f"搜索时间: {search_time_dfs}秒")
print(f"内存占用: {memory_usage_dfs[0]}字节")

# 宽度优先搜索测试
print("宽度优先搜索:")
path_bfs, nodes_searched_bfs, search_time_bfs, memory_usage_bfs = puzzle_8.breadth_first_search()
print(f"路径: {path_bfs}")
print(f"搜索节点数: {nodes_searched_bfs}")
print(f"搜索时间: {search_time_bfs}秒")
print(f"内存占用: {memory_usage_bfs[0]}字节")

# 启发式搜索（曼哈顿距离启发式）测试
print("启发式搜索（曼哈顿距离）:")
path_heuristic_manhattan, nodes_searched_heuristic_manhattan, search_time_heuristic_manhattan, memory_usage_heuristic_manhattan = puzzle_8.heuristic_search(
    heuristic_manhattan_distance)
print(f"路径: {path_heuristic_manhattan}")
print(f"搜索节点数: {nodes_searched_heuristic_manhattan}")
print(f"搜索时间: {search_time_heuristic_manhattan}秒")
print(f"内存占用: {memory_usage_heuristic_manhattan[0]}字节")

# 启发式搜索（错位数码数量启发式）测试
print("启发式搜索（错位数码数量）:")
path_heuristic_misplaced, nodes_searched_heuristic_misplaced, search_time_heuristic_misplaced, memory_usage_heuristic_misplaced = puzzle_8.heuristic_search(
    heuristic_misplaced_tiles)
print(f"路径: {path_heuristic_misplaced}")
print(f"搜索节点数: {nodes_searched_heuristic_misplaced}")
print(f"搜索时间: {search_time_heuristic_misplaced}秒")
print(f"内存占用: {memory_usage_heuristic_misplaced[0]}字节")

# 动态演示深度优先搜索过程
animate_search(puzzle_8, puzzle_8.depth_first_search)
