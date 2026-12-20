class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row = len(grid)
        col = len(grid[0])
        ans = 0
        def dfs(rows,cols):
            directions = [(-1,0),(1,0),(0,-1),(0,1)]
            grid[rows][cols] = "0"
            for r , c in directions:
                new_row = r + rows
                new_col = c + cols
                # (0,0) -> (1,0)
                if not (0 <= new_row < row and 0 <= new_col < col):
                    continue
                if grid[new_row][new_col] == "0":
                    continue
                dfs(new_row,new_col)
                # dfs(1,0)

        for i in range(row):
            for j in range(col):
                if grid[i][j] == "1":
                    ans +=1 
                    dfs(i,j)
        return ans

