class Solution:
    # backtracking with hash set
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited = set()
        def dfs(i, r, c):
            if i == len(word):
                return True

            if r < 0 or c < 0 or len(board) <= r or len(board[0]) <= c or (r, c) in visited:
                return False
            if board[r][c] != word[i]:
                return False

            visited.add((r, c)) # backtracking <- choose & explore
            for row in [r + 1, r - 1]:
                if dfs(i + 1, row, c):
                    return True
            for col in [c + 1, c - 1]:
                if dfs(i + 1, r, col):
                    return True
            visited.remove((r, c)) # backtracking <- undo (backtrack)
            return False
        
        for r in range(len(board)):
            for c in range(len(board[0])):
                if dfs(0, r, c):
                    return True
        return False
