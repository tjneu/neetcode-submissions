class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        
        m, n = len(board), len(board[0])
        wordLen = len(word)

        def get_neighbors(ch, x, y, visited):
            neis = []
            for i, j in [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]:
                if 0 <= i < m and 0 <= j < n and ch == board[i][j] and visited[i][j] == -1:
                    neis.append([i, j])
            return neis

        def dfs(i, j, k, slate, visited):
            # print(i, j, k, slate, word[k])
            if k == wordLen:
                if "".join(slate[:]) == word:
                    return True

            visited[i][j] = 1
            neis = get_neighbors(word[k], i, j, visited)
            if len(neis) > 0:
                slate.append(word[k])
                for x, y in neis:
                    if dfs(x, y, k+1, slate, visited):
                        return True
                slate.pop()

            visited[i][j] = -1
            return False


        for i in range(m):
            for j in range(n):
                if board[i][j] == word[0]:
                    visited = [[-1] * n for _ in range(m)]
                    if dfs(i, j, 1, [word[0]], visited):
                        return True

        return False
        