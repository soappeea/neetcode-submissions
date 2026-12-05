class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        path = set()

        def dfs(r, c, i):
            # found word
            if i == len(word):
                return True

            # out of bounds or not on right track or already visited
            if (min(r,c) < 0 or r >= ROWS or c >= COLS or
                word[i] != board[r][c] or (r,c) in path):
                return False
            
            path.add((r, c))
            # check all 4 sides
            res = (dfs(r - 1, c, i + 1) or 
                    dfs(r + 1, c, i + 1) or 
                    dfs(r, c - 1, i + 1) or 
                    dfs(r, c + 1, i + 1))
            path.remove((r, c))
            return res

        # start searching at every cell
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True
            
        return False