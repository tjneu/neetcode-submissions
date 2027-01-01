class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        m = len(grid)
        n = len(grid[0])

        def get_neighbors(row, col):
            neighbors = []
            for i, j in ([row-1, col], [row+1, col], [row, col-1], [row, col+1]):
                if 0 <= i < m and 0 <= j < n and grid[i][j] == 1:
                    neighbors.append([i, j])
            return neighbors

        def largest_island_finder(i, j):
            count = 1
            queue = deque([[i, j]])
            while queue:
                row, col = queue.popleft()
                neighbors = get_neighbors(row, col)
                for x,y in neighbors:
                    grid[x][y] = 2
                    count += 1
                    queue.append([x,y])
            return count

        largest_so_far = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    grid[i][j] = 2
                    largest_so_far = max(largest_so_far, largest_island_finder(i, j))

        return largest_so_far