class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        def get_neighbors(row, col):
            neighbors = []
            for i, j in ([row-1, col], [row+1, col], [row, col-1], [row, col+1]):
                if 0 <= i < m and 0 <= j < n and grid[i][j] == 1:
                    neighbors.append([i, j])
            return neighbors


        def rotting_time():
            time = 0
            if len(rottens) == 0:
                return time
            queue = deque(rottens)

            while len(queue) > 0:
                new_queue = deque()  # FIX: collect all oranges rotted in the same minute

                while len(queue) > 0:  # FIX: process the entire current BFS level first
                    row, col = queue.popleft()
                    neighbors = get_neighbors(row, col)
                    for x, y in neighbors:
                        grid[x][y] = 2
                        new_queue.append([x, y])

                if len(new_queue) == 0:  # FIX: do not add time if nothing new rotted
                    break

                time += 1
                queue = new_queue

            return time

        m = len(grid)
        n = len(grid[0])

        # get only rotten tomatoes
        rottens = []
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    rottens.append([i, j])
        time = rotting_time()

        # check if all rotten
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    return -1

        return time