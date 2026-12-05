from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        islands = 0
        seen = set()

        def bfs(r, c):
            
            q = collections.deque()
            seen.add((r, c))
            q.append((r, c))

            while q:
                row, col = q.pop()
                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

                for dx, dy in directions:
                    r , c = row + dx, col + dy
                    if (r in range(rows) and c in range(cols) and grid[r][c] == '1' and (r, c) not in seen):
                            q.append((r, c))
                            seen.add((r, c))
                            


        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in seen:
                    bfs(r,c)
                    islands += 1
                
        return islands

        