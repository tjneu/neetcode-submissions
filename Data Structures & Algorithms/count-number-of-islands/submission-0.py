class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        n = len(grid)
        m = len(grid[0])
        visited = [[-1] * m for i in range(n)]

        DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def get_neighbors(row, col):
            neighbors = []
            for dr, dc in DIRECTIONS:
                nr, nc = row + dr, col + dc
                if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == "1":
                    neighbors.append((nr, nc))
            return neighbors
        
        def islands_counter(i, j):
            
            if i == n and j == m:
                return
            
            neighbors = get_neighbors(int(i), int(j))
            for neighbor in neighbors:
                x, y = neighbor
                if visited[x][y] == -1:
                    visited[x][y] = 1
                    if grid[x][y] == "1":
                        islands_counter(x, y)
            return

        ncc = 0
        for i in range(n):
            for j in range(m):
                # print("here", i, j)
                if visited[i][j] == -1 and grid[i][j] == "1":
                    islands_counter(i, j)
                    ncc += 1

        return ncc