class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        gates = []
        rooms = grid
        m = len(rooms)
        n = len(rooms[0])
        INF = 2147483647
    
        def get_neighbors(row, col):
            neighbors = []
            for x, y in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)):
                if 0 <= x < m and 0 <= y < n and rooms[x][y] == INF:
                    neighbors.append([x, y])
            return neighbors


        def dist_from_gate():
            queue = deque(gates)
            while len(queue) > 0:
                row, col = queue.popleft()
                neighbors = get_neighbors(row, col)
                for x, y in neighbors:
                    rooms[x][y] = min(rooms[x][y], rooms[row][col]+1)
                    queue.append([x, y])

        for i in range(m):
            for j in range(n):
                if rooms[i][j] == 0:
                    gates.append([i, j])

        dist_from_gate()
        # return rooms