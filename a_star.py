import heapq

class Node:
    def __init__(self, x, y, g, h, parent=None, direction=None):
        self.x = x
        self.y = y
        self.g = g  # Cost from start
        self.h = h  # Heuristic cost to end
        self.f = g + h
        self.parent = parent
        self.direction = direction  # Direction taken to reach this node ('U', 'D', 'L', 'R')

    def __lt__(self, other):
        return self.f < other.f

def heuristic(x, y, target_x, target_y):
    # Manhattan distance
    return abs(x - target_x) + abs(y - target_y)

def get_neighbors(node, grid, N):
    neighbors = []
    # Directions: Up, Down, Left, Right
    # (dx, dy, direction_char)
    directions = [(-1, 0, 'U'), (1, 0, 'D'), (0, -1, 'L'), (0, 1, 'R')]

    for dx, dy, direction in directions:
        new_x, new_y = node.x + dx, node.y + dy

        # Check boundaries
        if 0 <= new_x < N and 0 <= new_y < N:
            # Check if cell is not blocked (1 is open, 0 is blocked)
            if grid[new_x][new_y] == 1:
                neighbors.append((new_x, new_y, direction))
    
    return neighbors

def a_star_search(grid, N):
    start_x, start_y = 0, 0
    target_x, target_y = N - 1, N - 1

    # Check if start or end is blocked
    if grid[start_x][start_y] == 0 or grid[target_x][target_y] == 0:
        return "No Path"

    open_list = []
    closed_set = set()

    # Create start node
    h_start = heuristic(start_x, start_y, target_x, target_y)
    start_node = Node(start_x, start_y, 0, h_start)
    
    heapq.heappush(open_list, start_node)
    
    # Keep track of visited nodes with their lowest g cost to avoid cycles and redundant processing
    # Key: (x, y), Value: g_cost
    g_costs = {(start_x, start_y): 0}

    while open_list:
        current_node = heapq.heappop(open_list)

        if current_node.x == target_x and current_node.y == target_y:
            return reconstruct_path(current_node)

        if (current_node.x, current_node.y) in closed_set:
            continue
        
        closed_set.add((current_node.x, current_node.y))

        for next_x, next_y, direction in get_neighbors(current_node, grid, N):
            if (next_x, next_y) in closed_set:
                continue

            new_g = current_node.g + 1
            
            if (next_x, next_y) not in g_costs or new_g < g_costs[(next_x, next_y)]:
                g_costs[(next_x, next_y)] = new_g
                h_new = heuristic(next_x, next_y, target_x, target_y)
                new_node = Node(next_x, next_y, new_g, h_new, current_node, direction)
                heapq.heappush(open_list, new_node)

    return "No Path"

def reconstruct_path(node):
    path = []
    while node.parent:
        path.append(node.direction)
        node = node.parent
    return "".join(reversed(path))

if __name__ == "__main__":
    def run_test_case(test_id, N, m, description):
        print(f"\n--- Test Case {test_id}: {description} ---")
        print("Input Grid:")
        for row in m:
            print(row)
        result = a_star_search(m, N)
        print("Path found:", result)

    # Case 1: Original Example (Standard Path)
    N1 = 4
    m1 = [
        [1, 0, 0, 0],
        [1, 1, 0, 1],
        [1, 1, 0, 0],
        [0, 1, 1, 1]
    ]
    run_test_case(1, N1, m1, "Standard Path (Original Example)")

    # Case 2: No Path (Blocked)
    N2 = 4
    m2 = [
        [1, 0, 0, 0],
        [1, 1, 0, 1],
        [0, 0, 0, 0],  # Wall blocking the way
        [0, 1, 1, 1]
    ]
    run_test_case(2, N2, m2, "No Path (Blocked)")

    # Case 3: Complex Path (Zig-Zag requiring Left/Up moves)
    # Path should go Right -> Down -> Left -> Down -> Right
    N3 = 5
    m3 = [
        [1, 1, 1, 1, 1],
        [0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0],
        [1, 1, 1, 1, 1]
    ]
    run_test_case(3, N3, m3, "Complex Path (Zig-Zag)")

    # Case 4: Blocked Start
    N4 = 3
    m4 = [
        [0, 1, 1], # Start is blocked
        [1, 1, 1],
        [1, 1, 1]
    ]
    run_test_case(4, N4, m4, "Blocked Start")
